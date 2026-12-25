# TÀI LIỆU HỌC LẬP TRÌNH PYTHON NÂNG CAO TOÀN TẬP (TỪ 3 ĐỀ ÔN TẬP)

> Phiên bản tổng hợp đầy đủ **10 chương** trong một file duy nhất (được ghép nối từ bộ file rời `00_OVERVIEW.md` đến `08_EXAM_PRACTICE.md`).
> Mọi tên file, công thức, cổng TCP (`65471`, `65473`, `65475`), dữ liệu mẫu và thông báo đều giữ **nguyên văn** theo 3 đề ôn tập PDF gốc.

## Mục lục tổng hợp

- **Chương 1.** Tổng quan kiến thức cần học (`00_OVERVIEW.md`)
- **Chương 2.** Python xử lý dữ liệu và hàm (`01_PYTHON_DATA.md`)
- **Chương 3.** Tkinter từ cơ bản đến hoàn chỉnh (`02_TKINTER.md`)
- **Chương 4.** Matplotlib và tích hợp Tkinter (`03_MATPLOTLIB.md`)
- **Chương 5.** Socket TCP từ nền tảng (`04_SOCKET_TCP.md`)
- **Chương 6.** Threading trong lập trình mạng (`05_THREADING.md`)
- **Chương 7.** Truyền file qua TCP (`06_FILE_TRANSFER.md`)
- **Chương 8.** Giải đầy đủ 6 dạng bài trong 3 đề ôn tập (`07_SIX_EXERCISES_SOLUTIONS.md`)
  - Bài 1 — Đề 01, Câu 1: Máy tính chỉ số BMI
  - Bài 2 — Đề 01, Câu 2: Chat 1-1 nói tự do bằng TCP (cổng `65471`)
  - Bài 3 — Đề 02, Câu 1: Thống kê điểm thi theo xếp loại (Menu, không Button)
  - Bài 4 — Đề 02, Câu 2: Gửi file bằng TCP (cổng `65473`)
  - Bài 5 — Đề 03, Câu 1: Chuyển đổi nhiệt độ trong tuần (Radiobutton, đường)
  - Bài 6 — Đề 03, Câu 2: Server nhận tin từ nhiều client bằng TCP (cổng `65475`)
- **Chương 9.** So sánh và nhận diện dạng bài (`08_EXAM_PRACTICE.md`)
- **Chương 10.** Luyện tập, đề thi thử 75 phút và đáp án chi tiết (`08_EXAM_PRACTICE.md`)

---

# Chương 1. Tổng quan kiến thức cần học

Trước khi lao vào viết code, bước thông minh nhất là **nhìn từ trên xuống** xem 3 đề ôn tập thực chất kiểm tra những gì. Khi nhìn thấy bức tranh toàn cảnh, bạn sẽ bất ngờ nhận ra: *6 bài nhìn có vẻ khác nhau, nhưng thực ra chỉ xoay quanh 2 khuôn mẫu lớn!*

---

## 1.1. Phân tích cấu trúc 3 đề ôn tập

Cả 3 đề đều có cấu trúc **giống hệt nhau**:
- Thời gian làm bài: **75 phút**.
- Số câu: **2 câu × 5,0 điểm = 10,0 điểm**.
- **Câu 1 (5,0 điểm)** — luôn là **Ứng dụng giao diện (GUI) bằng Tkinter + Biểu đồ Matplotlib + Xử lý dữ liệu đầu vào**.
- **Câu 2 (5,0 điểm)** — luôn là **Chương trình mạng TCP gồm 2 file (Server và Client) bằng Socket**.

Bảng tổng hợp chi tiết cả 3 đề (giữ nguyên tên file, cổng mạng, dữ liệu mẫu và yêu cầu gốc):

| Đề | Câu | Tên bài toán | File nộp (lưu ý thêm MSSV theo yêu cầu từng đề) | Cổng TCP / Thư viện chính | Trọng tâm |
| --- | --- | --- | --- | --- | --- |
| **Đề 01** | Câu 1 | Máy tính chỉ số BMI | `MSSV_Cau1.py` | Tkinter + Matplotlib (`bar`) | `grid()`, `Entry`, `Button`, validate số thực, xóa ô nhập, thêm cột + ghi số trên đầu cột |
| **Đề 01** | Câu 2 | Chat 1-1 nói tự do | `hoi_thoai_server.py`, `hoi_thoai_client.py` (thêm `MSSV_` phía trước) | TCP cổng `65471` + Socket + Threading | `SOCK_STREAM`, `Thread(daemon=True)`, UTF-8 tiếng Việt, gõ `q` thoát, bắt `b""` và `OSError` |
| **Đề 02** | Câu 1 | Thống kê điểm thi theo xếp loại | `MSV_ho_ten_cau1.py` | Tkinter (`Menu`, **không dùng `Button`**) + Matplotlib (`pie`) | Tách chuỗi dấu phẩy, validate `[0, 10]`, đếm 4 mốc xếp loại, bỏ mục 0, `savefig("thongke.png")` |
| **Đề 02** | Câu 2 | Gửi file bằng TCP | `msv_ho_ten_client.py`, `msv_ho_ten_server.py` | TCP cổng `65473` + Socket + `os` + `sys` | Header `ten_file\|kich_thuoc\n`, đọc/ghi `"rb"`/`"wb"`, chunk `4096`, tiến độ `%`, `basename`, `makedirs` |
| **Đề 03** | Câu 1 | Chuyển đổi nhiệt độ 7 ngày | `MSV_ho_ten_cau1.py` | Tkinter (`Radiobutton`, `StringVar`) + Matplotlib (`plot`) | Đúng 7 giá trị, chuyển C↔F, `mean`/`max`/`min`, vẽ đường có marker tròn, `clear()` vẽ lại |
| **Đề 03** | Câu 2 | Server nhận tin từ nhiều Client | `msv_ho_ten_server.py`, `msv_ho_ten_client.py` | TCP cổng `65475` + Socket + Threading | `while True: accept()`, 1 luồng/client, `ConnectionRefusedError`, gửi liên tục từ nhiều terminal |

> **Lưu ý về quy tắc đặt tên file trong đề gốc:**
> - **Đề 01**: Câu 1 nộp `MSSV_Cau1.py`. Câu 2 đặt tên đúng như đề (`hoi_thoai_server.py`, `hoi_thoai_client.py`) và thêm `MSSV_` phía trước (ví dụ `MSSV_hoi_thoai_server.py`, `MSSV_hoi_thoai_client.py`).
> - **Đề 02**: Câu 1 nộp `MSV_ho_ten_cau1.py`. Câu 2 nộp `msv_ho_ten_client.py` và `msv_ho_ten_server.py`.
> - **Đề 03**: Câu 1 nộp `MSV_ho_ten_cau1.py`. Câu 2 nộp `msv_ho_ten_server.py` và `msv_ho_ten_client.py`.
> Khi đi thi, luôn đọc kỹ khung *Lưu ý* trên đầu tờ đề để đặt tên đúng từng ký tự!

---

## 1.2. Ma trận đối chiếu: Kiến thức nào xuất hiện ở câu nào?

Bảng dưới đây giúp bạn thấy rõ **mức độ tái sử dụng kiến thức**. Ký hiệu `✅` = bắt buộc dùng trực tiếp trong bài, `🔸` = kiến thức hỗ trợ/liên quan (ví dụ dùng `max()` để đặt trục y cho đẹp), `—` = không dùng.

### Nhóm A — Python xử lý dữ liệu và hàm

| Kiến thức | Đ1-C1 (BMI) | Đ1-C2 (Chat) | Đ2-C1 (Điểm) | Đ2-C2 (File) | Đ3-C1 (Nhiệt) | Đ3-C2 (Multi) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Chuỗi (`strip()`, `split()`, `f-string`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `list` và thao tác (`append`, `len`, duyệt) | ✅ | — | ✅ | — | ✅ | — |
| Vòng lặp `for` / `while` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Điều kiện `if` / `elif` / `else` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Hàm `def`, tham số, `return` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ép kiểu (`float()`, `int()`) | ✅ | — | ✅ | ✅ | ✅ | — |
| `try / except` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `round()` / định dạng `.1f` | ✅ | — | 🔸 | — | ✅ | — |
| `sum()`, `max()`, `min()`, `len()` | 🔸 | — | ✅ | 🔸 (`min`) | ✅ | — |
| `input()` / `Entry.get()` | ✅ (`Entry`) | ✅ (`input`) | ✅ (`Entry`) | 🔸 (`sys.argv`) | ✅ (`Entry`) | ✅ (`input`) |

### Nhóm B & C — Tkinter & Matplotlib

| Kiến thức | Đ1-C1 (BMI) | Đ2-C1 (Điểm) | Đ3-C1 (Nhiệt) |
| --- | :---: | :---: | :---: |
| `Tk()`, `mainloop()` | ✅ | ✅ | ✅ |
| `Label`, `Entry` | ✅ | ✅ | ✅ |
| `Button` + `command` | ✅ | ❌ (Cấm dùng!) | ✅ |
| `Radiobutton`, `StringVar` | — | — | ✅ |
| `Menu`, `add_command()` | — | ✅ | — |
| `Frame` / `LabelFrame` | ✅ | ✅ | ✅ |
| `grid()` / `pack()` | ✅ | ✅ | ✅ |
| `Entry.get()`, `delete()`, `insert()` | ✅ | ✅ (`get`) | ✅ (`get`) |
| `messagebox.showerror()` / `showinfo()` | ✅ (`showerror`) | ✅ (cả hai) | ✅ (`showerror`) |
| `Figure`, `Axes`, `FigureCanvasTkAgg`, `draw()` | ✅ | ✅ | ✅ |
| `ax.clear()` (xóa hình cũ vẽ lại) | ✅ | ✅ | ✅ |
| `ax.bar()` + `ax.text()` | ✅ | — | — |
| `ax.pie()` + `autopct` + `labels` | — | ✅ | — |
| `ax.plot()` + `marker` | — | — | ✅ |
| `set_title()`, `set_ylabel()` | ✅ | ✅ (`set_title`) | ✅ |
| `fig.savefig()` | — | ✅ | — |

*(Lưu ý: `legend()` không bắt buộc trong Đề 02 nếu đã có `labels` gắn trực tiếp lên từng lát bánh giống Hình 1, nhưng tài liệu vẫn hướng dẫn cả 2 cách vì đề ghi "nhãn hoặc chú thích".)*

### Nhóm D, E & F — Socket TCP, Threading & Truyền file

| Kiến thức | Đ1-C2 (Chat 1-1) | Đ2-C2 (Gửi file) | Đ3-C2 (Multi-client) |
| --- | :---: | :---: | :---: |
| `socket.socket(AF_INET, SOCK_STREAM)` | ✅ | ✅ | ✅ |
| `bind(("0.0.0.0", PORT))`, `listen()`, `accept()` | ✅ | ✅ | ✅ |
| `connect((HOST, PORT))` + `sys.argv[1]` (mặc định `127.0.0.1`) | ✅ | ✅ | ✅ |
| `send()` / `sendall()` / `recv()` / `close()` | ✅ | ✅ | ✅ |
| `encode("utf-8")` / `decode("utf-8")` | ✅ | ✅ (header) | ✅ |
| Phát hiện ngắt kết nối (`b""`, `OSError`) | ✅ | ✅ | ✅ |
| Bắt `ConnectionRefusedError` | 🔸 (nên có) | 🔸 (nên có) | ✅ |
| `threading.Thread(target, args, daemon=True)` | ✅ | — | ✅ |
| Vòng lặp `accept()` liên tục | — | ✅ | ✅ |
| `rb` / `wb`, chunk `4096` byte | — | ✅ | — |
| Giao thức `ten_file\|kich_thuoc\n`, `recv(min(4096, con_lai))` | — | ✅ | — |
| Tính tiến độ `%` | — | ✅ | — |
| `os.path.basename()`, `os.makedirs()`, `os.path.getsize()` | — | ✅ | — |

---

## 1.3. Phân loại kiến thức theo mức độ quan trọng

Để tối ưu thời gian ôn thi, hãy chia kiến thức thành 3 tầng ưu tiên:

### Tầng 1 — Sống còn (xuất hiện ở 4–6/6 bài, sai là mất điểm nặng)
1. **Kiểm tra dữ liệu đầu vào (`try/except`, `if/elif/else`, `strip()`, `split()`)** — Sai 1 bước validate là trượt ngay 1,0 điểm.
2. **Xử lý hàm (`def`), callback `command` (không có `()`)** — Nếu viết nhầm `command=tinh_bmi()` thì chương trình chạy sai hoàn toàn.
3. **Bộ khung Tkinter + nhúng Matplotlib (`Figure`, `Axes`, `FigureCanvasTkAgg`, `ax.clear()`, `canvas.draw()`)** — Chiếm 100% điểm Câu 1 ở cả 3 đề (5,0/10 điểm!).
4. **Bộ khung Socket TCP Server & Client (`socket`, `bind`, `listen`, `accept`, `connect`, `sendall`, `recv`, `close`, UTF-8)** — Chiếm 100% điểm Câu 2 ở cả 3 đề (5,0/10 điểm!).

### Tầng 2 — Đặc trưng từng đề (dùng ở 2/6 bài, cần thuộc nằm lòng cách dùng)
5. **`threading.Thread(target=..., args=..., daemon=True)`** — Bắt buộc trong Chat 1-1 (Đề 01) và Multi-client (Đề 03).
6. **Xử lý ngắt kết nối an toàn (`recv()` trả `b""`, `OSError`, `ConnectionRefusedError`)** — Chiếm 1,0–1,25 điểm ở Câu 2.
7. **`sys.argv`** — Dùng lấy IP server hoặc đường dẫn file ở cả 3 bài Câu 2!
8. **Thống kê cơ bản (`sum`, `max`, `min`, `len`, `round`)** — Dùng trong Đề 01, 02, 03 Câu 1.

### Tầng 3 — Chuyên biệt (xuất hiện đúng 1/6 bài, nhưng dễ học và ăn trọn điểm)
9. **`Menu` + `add_command()` + `fig.savefig()`** (Đề 02 Câu 1).
10. **`Radiobutton` + `StringVar`** (Đề 03 Câu 1).
11. **`ax.bar()` + `ax.text()` ghi số trên đầu cột + `Entry.delete()`** (Đề 01 Câu 1).
12. **`ax.pie()` + `autopct` + lọc bỏ mục `0`** (Đề 02 Câu 1).
13. **`ax.plot()` + `marker="o"`** (Đề 03 Câu 1).
14. **Truyền file nhị phân `rb`/`wb` + tách header `\n` + `recv(min(4096, con_lai))` + `os.path.basename()` + `os.makedirs()`** (Đề 02 Câu 2).

---

## 1.4. Những kiến thức "ẩn" không viết thẳng trong đề nhưng bắt buộc phải biết

Đề thi chỉ yêu cầu kết quả, không giải thích mọi chi tiết kỹ thuật. Dưới đây là những kiến thức *bắt buộc phải học* dù tên của nó không xuất hiện trên mặt giấy:

1. **`SO_REUSEADDR`** (tuỳ chọn socket): Khi bạn chạy server rồi tắt, hệ điều hành đôi khi giữ cổng đó khoảng 30–60 giây. Thêm `server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)` giúp bạn chạy lại ngay lập tức mà không gặp lỗi `Address already in use` trong phòng thi.
2. **Đọc header từng byte tới `\n` (trong Đề 02 Câu 2)**: Đề chỉ nói *"Server đọc dòng tiêu đề, nhận đúng kich_thuoc byte"*, nhưng vì TCP là **luồng byte** (byte stream), nếu bạn gọi `conn.recv(1024)` để đọc header, TCP có thể giao luôn cả header *cộng với 1000 byte đầu của file ảnh* → file ảnh lưu xuống bị mất 1000 byte đầu và hỏng! Do đó bắt buộc phải hiểu bản chất TCP để đọc từng byte `recv(1)` cho đến `b"\n"`.
3. **Tuple 1 phần tử `(conn,)`**: Trong `threading.Thread(target=xu_ly, args=(conn,))`, thiếu dấu phẩy sau `conn` sẽ gây lỗi `TypeError` khó hiểu.
4. **Cơ chế `ax.clear()` và `canvas.draw()`**: Không gọi `clear()` sẽ vẽ chồng biểu đồ cũ lên mới; không gọi `draw()` thì cửa sổ đứng im không cập nhật hình!
5. **Cờ dừng / tránh in lỗi giả khi tự thoát (Đề 01 Câu 2)**: Khi chính mình gõ `q` và gọi `sock.close()`, luồng phụ đang kẹt ở `recv()` sẽ ném ra `OSError`. Nếu không có biến cờ báo "mình tự thoát", màn hình sẽ in nhầm `"Bạn kia đã thoát"`.
6. **Chống ghi đè cột trùng tên trong `bar()` (Đề 01 Câu 1)**: Nếu 2 người cùng tên `"An"`, gọi `ax.bar(ds_ten, ds_bmi)` sẽ vẽ 2 cột đè lên nhau! Phải dùng `range(len(ds_ten))` làm vị trí x rồi gắn nhãn tên bằng `set_xticks` + `set_xticklabels`.

---

## 1.5. Sơ đồ phụ thuộc giữa các kiến thức

Hãy đọc sơ đồ từ **trên xuống dưới** — một ô ở dưới cần kiến thức từ các ô có mũi tên chỉ vào nó:

```mermaid
flowchart TD
    A["Chương 2: Python xử lý dữ liệu và hàm<br/>(str, list, if/for/while, def, try/except, round, sum/max/min)"]
    B["Chương 3: Tkinter<br/>(Tk, Label, Entry, Button, Radiobutton, Menu, grid/pack, command, messagebox)"]
    C["Chương 4: Matplotlib<br/>(Figure, Axes, bar, pie, plot, savefig, FigureCanvasTkAgg)"]
    D["Chương 5: Socket TCP<br/>(IP/Port, SOCK_STREAM, bind/listen/accept/connect, sendall/recv, UTF-8)"]
    E["Chương 6: Threading<br/>(Thread, target, args, daemon=True, xử lý song song)"]
    F["Chương 7: Truyền file TCP<br/>(rb/wb, header\\n, chunk 4096, os.path.basename, os.makedirs)"]

    G1["Đề 01 - Câu 1: BMI + Biểu đồ cột"]
    G2["Đề 02 - Câu 1: Thống kê điểm + Menu + Pie"]
    G3["Đề 03 - Câu 1: Nhiệt độ + Radiobutton + Line"]
    N1["Đề 01 - Câu 2: Chat 1-1 TCP"]
    N2["Đề 02 - Câu 2: Gửi file TCP"]
    N3["Đề 03 - Câu 2: Multi-client TCP"]

    A --> B
    A --> D
    B --> C
    C --> G1
    C --> G2
    C --> G3
    D --> E
    D --> F
    E --> N1
    E --> N3
    F --> N2
```

---

## 1.6. Chiến lược phân bổ 75 phút trong phòng thi

Khi nhận đề thi thật (2 câu × 5,0 điểm, 75 phút):

| Mốc thời gian | Việc cần làm | Mục tiêu |
| --- | --- | --- |
| Phút 0–5 | Đọc kỹ cả 2 câu, gạch chân: tên file, cổng TCP, tên nhãn, điều kiện validate, thông báo lỗi | Không làm sai yêu cầu lặt vặt |
| Phút 5–10 | Dựng giao diện Tkinter Câu 1 trước (chưa viết xử lý) → chạy thử xem hiện cửa sổ đúng bố cục chưa | Chắc chắn 1,0–1,25 điểm đầu |
| Phút 10–25 | Viết validate + tính toán + hiển thị kết quả Câu 1 | Chắc chắn thêm 2,25 điểm |
| Phút 25–35 | Nhúng Matplotlib, vẽ biểu đồ, xóa hình cũ/ghi số/`savefig`, test dữ liệu mẫu của đề | Hoàn thành trọn vẹn Câu 1 (5,0đ) |
| Phút 35–45 | Viết Server + Client khung TCP Câu 2 → chạy thử 2 terminal kết nối được nhau | Chắc chắn 1,0–1,25 điểm mạng |
| Phút 45–65 | Bổ sung Threading / truyền file chunk / UTF-8 / bắt lỗi ngắt kết nối | Hoàn thành Câu 2 (5,0đ) |
| Phút 65–75 | Test tất cả trường hợp biên (nhập rỗng, nhập chữ, vượt ngưỡng, gõ `q`, tắt đột ngột), kiểm tra đúng **tên file nộp bài** | Tránh mất điểm oan |

> **Chìa khóa tâm lý:** Dù bạn giỏi mạng hơn hay giỏi GUI hơn, hãy luôn **làm Câu 1 hoặc phần khung chạy được của từng câu trước**, rồi mới hoàn thiện dần các ý khó. Code chạy được đúng 80% yêu cầu luôn an toàn hơn code viết 100% nhưng lỗi cú pháp không chạy được!

Sẵn sàng chưa? Chúng ta bắt đầu **Chương 2** ở [01_PYTHON_DATA.md](./01_PYTHON_DATA.md)!

---

# Chương 2. Python xử lý dữ liệu và hàm

Trước khi vẽ biểu đồ hay truyền dữ liệu qua mạng, mọi chương trình trong 3 đề thi đều phải làm một việc gốc rễ: **nhận dữ liệu dạng chữ → kiểm tra hợp lệ → chuyển thành số → tính toán → trả về kết quả**. Chương này ôn lại đúng những phần Python cốt lõi dùng trực tiếp trong cả 3 đề.

Mỗi mục đều trình bày theo đúng **7 bước chuẩn**: Khái niệm → Cú pháp → Giải thích thành phần → Ví dụ đơn giản → Ví dụ gần đề thi → Lỗi thường gặp → Bài tập nhỏ.

---

## 2.1. Biến và kiểu dữ liệu

### 1. Khái niệm
**Biến** (*variable*) là cái tên bạn đặt ra để giữ một giá trị trong bộ nhớ máy tính. **Kiểu dữ liệu** (*data type*) cho Python biết giá trị đó là số nguyên, số thực, chữ hay dữ liệu nhị phân thô.

Trong 3 đề thi, bạn dùng 5 kiểu dữ liệu chính:
- `int`: số nguyên (ví dụ cổng mạng `65471`, số sinh viên `10`, số byte `4096`).
- `float`: số thực có phần thập phân (ví dụ cân nặng `65.5`, điểm `8.5`, nhiệt độ `28.3`).
- `str`: chuỗi ký tự / văn bản (ví dụ họ tên `"An"`, dãy điểm `"8, 7.5, 9"`).
- `bool`: đúng/sai (`True` hoặc `False`, ví dụ cờ `da_thoat = False`).
- `bytes`: dãy byte thô dùng để gửi/nhận qua mạng và đọc/ghi file nhị phân (ví dụ `b"OK\n"`, `b""`).

### 2. Cú pháp
```python
ten_bien = gia_tri
```

### 3. Giải thích từng thành phần
- `ten_bien`: tên do bạn tự đặt, không bắt đầu bằng số, không chứa dấu cách, nên đặt theo kiểu `snake_case` (chữ thường nối nhau bằng `_`, ví dụ `can_nang`, `ds_diem`).
- `=`: dấu **gán giá trị** (lấy giá trị bên phải cất vào tên bên trái), **không phải** phép so sánh bằng (so sánh bằng là `==`).
- `gia_tri`: dữ liệu muốn lưu. Python tự đoán kiểu dữ liệu dựa trên giá trị bạn gán.

### 4. Ví dụ đơn giản
```python
ho_ten = "An"          # str
tuoi = 20              # int
diem_tb = 8.5          # float
da_dat = True          # bool
du_lieu_mang = b"OK"   # bytes

print(type(ho_ten), type(tuoi), type(diem_tb), type(da_dat), type(du_lieu_mang))
```

### 5. Ví dụ gần với đề thi
```python
# Hằng số cấu hình ở đầu file Server TCP (Đề 02)
HOST = "0.0.0.0"       # str: lắng nghe mọi card mạng
PORT = 65473           # int: cổng TCP
BUFFER_SIZE = 4096     # int: kích thước mỗi khối gửi/nhận (byte)

# Dữ liệu một lần tính BMI (Đề 01)
ten = "An"
can_nang = 65.0
chieu_cao = 1.70
bmi = can_nang / (chieu_cao ** 2)
print(f"{ten}: {bmi:.1f}")
```

### 6. Lỗi thường gặp
- Nhầm `=` (gán) với `==` (so sánh): viết `if diem = 8:` sẽ gây `SyntaxError`.
- Nhầm `str` với `float`: `"65"` (có dấu ngoặc kép) là chữ, không thể chia được cho `1.7 ** 2` → phải ép kiểu `float("65")`.
- Nhầm `str` với `bytes`: qua Socket bắt buộc gửi `bytes` (`b"OK\n"` hoặc `"xin chào".encode("utf-8")`), không gửi trực tiếp `str`.

### 7. Bài tập nhỏ
Khai báo 4 biến lưu thông tin một sinh viên: tên (`str`), mã số sinh viên (`str` — vì có thể bắt đầu bằng số 0), tuổi (`int`), điểm trung bình (`float`), rồi in ra kiểu của từng biến bằng `type()`.

---

## 2.2. Chuỗi (`str`) và các phương thức xử lý chuỗi

### 1. Khái niệm
**Chuỗi** (*string*) là dãy ký tự nằm trong cặp dấu nháy đơn `'...'` hoặc nháy kép `"..."`. Trong đề thi, mọi thứ người dùng gõ vào `input()` hoặc ô `Entry` của Tkinter đều là chuỗi — bạn **bắt buộc** phải làm sạch và tách chuỗi trước khi tính toán.

### 2. Cú pháp
```python
chuoi_sach = chuoi.strip()               # Xóa khoảng trắng (và \n, \t) ở 2 đầu
danh_sach = chuoi.split(",")             # Tách chuỗi thành list theo dấu phân cách
chuoi_thuong = chuoi.lower()             # Chuyển sang chữ thường
chuoi_ket_qua = f"BMI = {bmi:.1f}"       # Ghép biến vào chuỗi (f-string)
du_lieu_byte = chuoi.encode("utf-8")     # Đổi str -> bytes (hỗ trợ tiếng Việt)
chuoi_goc = du_lieu_byte.decode("utf-8") # Đổi bytes -> str
```

### 3. Giải thích từng thành phần
- `.strip()`: bỏ dấu cách thừa ở đầu và cuối chuỗi (ví dụ `"  An  "` → `"An"`, `"   "` → `""`). Rất quan trọng khi kiểm tra người dùng có nhập chuỗi rỗng hay toàn dấu cách không!
- `.split(sep)`: cắt chuỗi tại mọi vị trí có `sep` và trả về một `list` các chuỗi con. Ví dụ `"8, 7.5, 9".split(",")` → `["8", " 7.5", " 9"]`. Lưu ý: sau khi `split`, các phần tử vẫn có thể còn dấu cách thừa nên phải gọi `.strip()` trên từng phần tử.
- `.lower()`: biến `"Q"` thành `"q"` (hữu ích khi muốn người dùng gõ `q` hay `Q` đều hiểu là thoát, tuy nhiên hãy đọc kỹ xem đề có phân biệt hoa/thường không).
- `f"...{bien:.1f}..."`: **f-string** (*formatted string literal*), cách gọn nhất để nhúng giá trị biến vào chuỗi. Phần `:.1f` nghĩa là hiển thị số thực với đúng **1 chữ số sau dấu phẩy** (ví dụ `86.0` không bị cắt thành `86`).
- `.encode("utf-8")` / `.decode("utf-8")`: bảng mã **UTF-8** chuyển ký tự tiếng Việt có dấu (như `ạ, ă, ệ, đ`) thành dãy byte để truyền qua mạng TCP, và dịch ngược lại khi nhận.

### 4. Ví dụ đơn giản
```python
raw = "   Xin chào Python   "
print("Gốc:", repr(raw))
print("Sau strip:", repr(raw.strip()))

chuoi_so = "10, 20, 30"
print("Sau split:", chuoi_so.split(","))

ten = "Bình"
diem = 8.0
print(f"Bạn {ten} đạt {diem:.1f} điểm")
```

### 5. Ví dụ gần với đề thi
```python
# Tách dòng tiêu đề trong bài gửi file TCP (Đề 02 - Câu 2)
dong_tieu_de = "anh.jpg|200000\n"
ten_file, kich_thuoc_str = dong_tieu_de.strip().split("|")
print("Tên file:", ten_file)
print("Kích thước (chữ):", kich_thuoc_str)

# Kiểm tra người dùng nhập toàn dấu cách (Đề 01 - Câu 1 & Câu 2)
ho_ten = "   "
if not ho_ten.strip():
    print("Họ tên đang để trống!")
```

### 6. Lỗi thường gặp
- Kiểm tra `if ho_ten == "":` thay vì `if not ho_ten.strip():` → nếu người dùng gõ 3 dấu cách `"   "`, chương trình tưởng là có tên!
- Quên `strip()` khi tách chuỗi: `"8.5, 7, 9".split(",")` giữ nguyên dấu cách trong `" 7"`, dù `float(" 7")` vẫn chạy nhưng `"   "` sẽ gây lỗi khi kiểm tra rỗng.
- Dùng `f"{x}"` thay vì `f"{x:.1f}"` → số `86.0` hoặc `22.5000000001` có thể hiển thị thừa/thiếu chữ số thập phân.
- Dùng `split("|")` với tên file có thể gây lỗi nếu không giới hạn — với bài thi có thể dùng `split("|", 1)` để tách đúng 2 phần.

### 7. Bài tập nhỏ
Cho chuỗi `nhiet_do = " 28, 30, 31, 33, 32, 29, 27 "`. Hãy viết code tách chuỗi này thành danh sách các chuỗi con **đã bỏ hết dấu cách thừa** ở mỗi phần tử, và in ra số lượng phần tử.

---

## 2.3. Danh sách (`list`) và các thao tác với `list`

### 1. Khái niệm
**Danh sách** (*list*) là kiểu dữ liệu lưu **nhiều giá trị theo thứ tự** trong cùng một biến. Mỗi phần tử có một vị trí gọi là **chỉ số** (*index*), bắt đầu đếm từ `0`.

Trong đề thi:
- Đề 01 (BMI): dùng `ds_ten = []` và `ds_bmi = []` để lưu lịch sử mỗi lần bấm nút "Tính BMI".
- Đề 02 (Điểm): dùng `ds_diem = []` chứa tất cả điểm vừa tách từ `Entry`.
- Đề 03 (Nhiệt độ): dùng `ds_nhiet = []` chứa 7 giá trị nhiệt độ sau chuyển đổi và `nhan_ngay = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]`.

### 2. Cú pháp
```python
ds = []                 # Tạo danh sách rỗng
ds = [10, 20, 30]       # Tạo danh sách có sẵn phần tử
ds.append(40)           # Thêm phần tử vào cuối danh sách
phan_tu_dau = ds[0]     # Truy cập theo chỉ số (bắt đầu từ 0)
so_luong = len(ds)      # Đếm số phần tử
```

### 3. Giải thích từng thành phần
- `[...]`: dấu ngoặc vuông tạo một `list`.
- `.append(gia_tri)`: nhét thêm 1 phần tử mới vào **cuối** danh sách (dùng rất nhiều khi đọc từng điểm hoặc lưu từng lần tính BMI).
- `ds[0]`: phần tử đầu tiên; `ds[-1]`: phần tử cuối cùng.
- `len(ds)`: trả về số lượng phần tử hiện có trong danh sách.

### 4. Ví dụ đơn giản
```python
ds_ten = []
ds_ten.append("An")
ds_ten.append("Bình")
ds_ten.append("Cường")

print("Danh sách:", ds_ten)
print("Người đầu tiên:", ds_ten[0])
print("Người cuối cùng:", ds_ten[-1])
print("Tổng số người:", len(ds_ten))
```

### 5. Ví dụ gần với đề thi
```python
# Lưu lịch sử BMI để vẽ biểu đồ cột (Đề 01 - Câu 1)
ds_ten = ["An", "Bình", "Cường", "Dung"]
ds_bmi = [22.5, 16.9, 28.3, 34.9]

# Lọc bỏ xếp loại có 0 sinh viên trước khi vẽ biểu đồ tròn (Đề 02 - Câu 1)
nhan_goc = ["Giỏi", "Khá", "Trung bình", "Yếu"]
dem_goc = [3, 0, 2, 1]

nhan_ve = []
dem_ve = []
for nhan, so_luong in zip(nhan_goc, dem_goc):
    if so_luong > 0:
        nhan_ve.append(nhan)
        dem_ve.append(so_luong)

print("Nhãn vẽ:", nhan_ve)
print("Số lượng vẽ:", dem_ve)
```
*(Hàm `zip(a, b)` ghép cặp phần tử tương ứng từ 2 danh sách: `("Giỏi", 3)`, `("Khá", 0)`, ...)*

### 6. Lỗi thường gặp
- Khai báo `ds_ten = []` **bên trong** hàm xử lý nút bấm → mỗi lần bấm nút, danh sách lại bị reset về rỗng nên biểu đồ chỉ còn 1 cột duy nhất! Phải khai báo `ds_ten = []`, `ds_bmi = []` **bên ngoài** hàm.
- Truy cập vượt chỉ số: `ds` có 3 phần tử (chỉ số `0, 1, 2`) mà gọi `ds[3]` → lỗi `IndexError`.
- Hai danh sách song song lệch độ dài (vd: `append` vào `ds_ten` nhưng quên `append` vào `ds_bmi`) → khi vẽ biểu đồ sẽ báo lỗi `ValueError: shape mismatch`.

### 7. Bài tập nhỏ
Cho `nhan = ["Giỏi", "Khá", "Trung bình", "Yếu"]` và `so_luong = [0, 5, 3, 0]`. Hãy tạo hai list mới chỉ giữ lại các xếp loại có số lượng lớn hơn 0, rồi in ra kết quả.

---

## 2.4. Vòng lặp `for` và `while`

### 1. Khái niệm
**Vòng lặp** (*loop*) giúp máy tính lặp lại một khối lệnh nhiều lần thay vì bạn phải gõ tay:
- Dùng `for` khi **biết trước** sẽ lặp qua từng phần tử của một `list`, `range(...)`, chuỗi...
- Dùng `while` khi **chưa biết trước** số lần lặp, cứ lặp chừng nào điều kiện còn đúng (ví dụ: server chờ client mãi mãi `while True`, hoặc nhận file đến khi `con_lai > 0`).

### 2. Cú pháp
```python
# Vòng lặp for
for bien in tap_hop:
    # khối lệnh thụt lề 4 dấu cách

# Vòng lặp while
while dieu_kien:
    # khối lệnh thụt lề 4 dấu cách
    # nhớ cập nhật điều kiện, hoặc dùng break để thoát
```

### 3. Giải thích từng thành phần
- `for bien in tap_hop:`: lần lượt lấy từng phần tử trong `tap_hop` gán vào `bien` rồi chạy khối lệnh bên trong.
- `range(n)`: tạo dãy số nguyên `0, 1, 2, ..., n-1`.
- `enumerate(ds)`: vừa lấy chỉ số `i`, vừa lấy giá trị `v` trong cùng một vòng lặp.
- `while dieu_kien:`: kiểm tra `dieu_kien`; nếu `True` thì chạy, nếu `False` thì dừng.
- `continue`: bỏ qua phần còn lại của lượt lặp hiện tại, nhảy ngay lên đầu vòng lặp để sang lượt tiếp theo (ví dụ: bỏ qua tin nhắn rỗng trong bài Chat!).
- `break`: thoát hẳn khỏi vòng lặp ngay lập tức (ví dụ: người dùng gõ `q` để thoát).

### 4. Ví dụ đơn giản
```python
# for với enumerate để ghi vị trí + giá trị
ds_diem = [8.5, 7.0, 9.0]
for i, diem in enumerate(ds_diem):
    print(f"Cột {i}: {diem}")

# while với continue và break
while True:
    tin = input("Nhập tin (gõ q để thoát): ").strip()
    if not tin:
        continue       # rỗng thì bỏ qua, quay lại nhập
    if tin == "q":
        print("Thoát!")
        break          # dừng vòng lặp
    print("Bạn vừa nhập:", tin)
```

### 5. Ví dụ gần với đề thi
```python
# Ghi số BMI lên đầu mỗi cột biểu đồ (Đề 01 - Câu 1)
ds_bmi = [22.5, 16.9, 28.3, 34.9]
for i, gia_tri in enumerate(ds_bmi):
    print(f"Đặt nhãn '{gia_tri:.1f}' tại x={i}, y={gia_tri + 0.5}")

# Mô phỏng vòng lặp nhận file theo từng khối 4096 byte (Đề 02 - Câu 2)
kich_thuoc = 10000
con_lai = kich_thuoc
while con_lai > 0:
    can_doc = min(4096, con_lai)
    print(f"Lần này yêu cầu recv({can_doc}) byte")
    con_lai -= can_doc
```

### 6. Lỗi thường gặp
- **Vòng lặp vô tận**: trong `while con_lai > 0:`, quên trừ `con_lai -= len(chunk)` khiến chương trình treo mãi mãi.
- Quên dấu `:` ở cuối dòng `for` hoặc `while`.
- Sai **thụt lề** (*indentation*): đặt `return` hoặc `break` nhầm bên trong hoặc ngoài vòng lặp. (Ví dụ: để `return` bên trong `for` sẽ dừng ngay ở phần tử đầu tiên!)

### 7. Bài tập nhỏ
Dùng vòng lặp `while` mô phỏng việc gửi file có kích thước `9500` byte với mỗi lần gửi tối đa `4096` byte. Sau mỗi lần gửi, in ra số byte đã gửi và số byte còn lại.

---

## 2.5. Câu lệnh điều kiện `if` / `elif` / `else`

### 1. Khái niệm
Câu lệnh điều kiện giúp chương trình **rẽ nhánh quyết định** tùy theo dữ liệu thực tế (ví dụ: xếp loại BMI, xếp loại điểm thi, kiểm tra người dùng có gõ `q` không, kiểm tra giá trị có nằm trong khoảng cho phép không).

### 2. Cú pháp
```python
if dieu_kien_1:
    # chạy khi dieu_kien_1 đúng
elif dieu_kien_2:
    # chạy khi dieu_kien_1 sai và dieu_kien_2 đúng
else:
    # chạy khi tất cả điều kiện trên đều sai
```

### 3. Giải thích từng thành phần
- Python kiểm tra lần lượt **từ trên xuống dưới**. Hễ gặp điều kiện **đầu tiên** đúng, nó chạy nhánh đó rồi **bỏ qua toàn bộ các nhánh còn lại**.
- `and` (và): cả 2 vế đều phải đúng.
- `or` (hoặc): chỉ cần 1 trong 2 vế đúng.
- `not`: đảo ngược đúng ↔ sai.
- Python cho phép viết **so sánh kẹp rất tự nhiên**: `0 <= diem <= 10` (tương đương `diem >= 0 and diem <= 10`).

### 4. Ví dụ đơn giản
```python
so = -5
if so > 0:
    print("Số dương")
elif so < 0:
    print("Số âm")
else:
    print("Số không")
```

### 5. Ví dụ gần với đề thi
```python
# Xếp loại BMI (Đề 01 - Câu 1)
# < 18.5: Gầy | 18.5..dưới 25: Bình thường | 25..dưới 30: Thừa cân | >= 30: Béo phì
def xep_loai_bmi(bmi):
    if bmi < 18.5:
        return "Gầy"
    elif bmi < 25:
        return "Bình thường"
    elif bmi < 30:
        return "Thừa cân"
    else:
        return "Béo phì"

# Xếp loại điểm thi (Đề 02 - Câu 1) — ĐÚNG tại các mốc 8, 6.5, 5
def xep_loai_diem(d):
    if d >= 8:
        return "Giỏi"
    elif d >= 6.5:
        return "Khá"
    elif d >= 5:
        return "Trung bình"
    else:
        return "Yếu"

print(xep_loai_bmi(22.5), xep_loai_bmi(25.0), xep_loai_bmi(30.0))
print(xep_loai_diem(8), xep_loai_diem(6.5), xep_loai_diem(5), xep_loai_diem(4.9))
```
> **Mẹo quan trọng về mốc ranh giới:** Nhờ đặc tính xét từ trên xuống của `if/elif`, ở câu xếp loại điểm bạn đã kiểm tra `d >= 8` trước, nên xuống `elif d >= 6.5:` chắc chắn `d` đã nhỏ hơn `8`! Nhưng hãy cẩn thận thứ tự: nếu bạn lỡ viết `if d >= 5:` lên đầu thì điểm `9` cũng sẽ bị xếp là "Trung bình"!

### 6. Lỗi thường gặp
- **Sai thứ tự `if/elif`**: đặt điều kiện rộng (`d >= 5`) trước điều kiện hẹp (`d >= 8`).
- **Dùng nhiều `if` rời rạc thay vì `elif`**: điểm `9` sẽ cộng dồn vào CẢ "Giỏi", "Khá" lẫn "Trung bình"!
- **Sai dấu `<` và `<=` tại mốc ranh giới**: Đề ghi *"từ 18.5 đến dưới 25"* tức là `18.5 <= bmi < 25`. Nhớ thử đúng giá trị biên `18.5`, `25`, `30`, `5`, `6.5`, `8`!
- Trong Đề 01 BMI, hãy dùng **cùng giá trị `bmi` đã làm tròn 1 chữ số** khi vừa hiển thị vừa xếp loại (ví dụ nếu `bmi_raw = 24.96` thì `round` ra `25.0`, nên xếp loại "Thừa cân" để không bị nghịch lý màn hình hiện `"BMI = 25.0 (Bình thường)"`).

### 7. Bài tập nhỏ
Viết hàm `kiem_tra_diem(d)` trả về `True` nếu `d` nằm trong đoạn `[0, 10]` và `False` nếu ngược lại. Thử với `-0.1`, `0`, `6.5`, `10`, `10.1`.

---

## 2.6. Hàm `def`, tham số và giá trị trả về

### 1. Khái niệm
**Hàm** (*function*) là một đoạn code được đặt tên để **tái sử dụng nhiều lần** và **chia nhỏ bài toán lớn thành các bước rõ ràng**. Trong Tkinter, nút bấm (`Button`) và `Menu` bắt buộc gọi một hàm mỗi khi người dùng nhấn; trong Threading, mỗi luồng phụ cũng chạy một hàm mục tiêu (`target=ten_ham`).

### 2. Cú pháp
```python
def ten_ham(tham_so_1, tham_so_2=gia_tri_mac_dinh):
    # xử lý bên trong hàm
    return ket_qua
```

### 3. Giải thích từng thành phần
- `def`: từ khóa báo cho Python biết bạn đang định nghĩa hàm.
- `ten_ham`: tên hàm (không dấu cách).
- `(tham_so_1, ...)`: dữ liệu đầu vào truyền vào cho hàm. Có thể **không có tham số** (ví dụ `def tinh_bmi():` khi gắn vào `Button`).
- `return ket_qua`: gửi kết quả ngược về chỗ đã gọi hàm và **kết thúc hàm ngay lập tức**. Nếu không có `return`, hàm mặc định trả về `None`.
- Lưu ý **hàm thoát sớm** (*early return*): khi kiểm tra dữ liệu thấy sai, gọi `messagebox.showerror(...)` rồi `return` ngay để không chạy tiếp phần tính toán bên dưới!

### 4. Ví dụ đơn giản
```python
def cong(a, b):
    return a + b

tong = cong(3, 5)
print("Tổng:", tong)
```

### 5. Ví dụ gần với đề thi
```python
# Hàm chuyển đổi nhiệt độ (Đề 03 - Câu 1)
def c_sang_f(c):
    return c * 9 / 5 + 32

def f_sang_c(f):
    return (f - 32) * 5 / 9

# Hàm xử lý validate kiểu "thoát sớm" (dùng chung cho cả 3 đề Câu 1)
def phan_tich_day_so(chuoi_nhap, min_val, max_val):
    chuoi_nhap = chuoi_nhap.strip()
    if not chuoi_nhap:
        return None, "Không được để trống dữ liệu!"

    ket_qua = []
    for phan in chuoi_nhap.split(","):
        phan = phan.strip()
        if not phan:
            return None, "Có phần tử rỗng giữa các dấu phẩy!"
        try:
            so = float(phan)
        except ValueError:
            return None, f"'{phan}' không phải là số hợp lệ!"
        if not (min_val <= so <= max_val):
            return None, f"Giá trị {so} phải nằm trong [{min_val}, {max_val}]!"
        ket_qua.append(so)

    return ket_qua, None   # trả về tuple (danh_sách, lỗi)

ds, loi = phan_tich_day_so("8.5, 7, 9", 0, 10)
print("Dữ liệu:", ds, "| Lỗi:", loi)
```

### 6. Lỗi thường gặp
- **Định nghĩa hàm xong quên gọi** (hoặc ngược lại, truyền vào `command=ten_ham()` có cặp ngoặc tròn → hàm chạy **ngay lúc mở app** chứ không đợi bấm nút!).
- Nhầm `print(kq)` với `return kq`: hàm chỉ `print` thì chỗ gọi nhận được `None`, không đem đi vẽ biểu đồ hay tính tiếp được.
- Định nghĩa biến bên ngoài rồi **gán lại** bên trong hàm (`biến = ...`) mà quên `global` (gây lỗi `UnboundLocalError`). Với `list.append(...)` thì **không cần** `global`, chỉ khi gán lại bằng dấu `=` mới cần!

### 7. Bài tập nhỏ
Viết hàm `tinh_bmi(can_nang, chieu_cao)` trả về tuple gồm `(bmi_lam_tron, xep_loai)`. Gọi thử hàm với `(65, 1.70)` và `(95, 1.65)`.

---

## 2.7. Ép kiểu dữ liệu

### 1. Khái niệm
**Ép kiểu** (*type casting*) là chuyển một giá trị từ kiểu dữ liệu này sang kiểu dữ liệu khác. Cần thiết vì:
- `Entry.get()` và `input()` luôn trả về `str`.
- Header gửi qua TCP `"anh.jpg|200000\n"` sau khi tách cũng cho `"200000"` là `str`, phải ép `int("200000")` mới dùng được làm số byte!

### 2. Cú pháp
```python
so_nguyen = int("200000")      # str -> int
so_thuc = float("65.5")        # str -> float
chuoi = str(65473)             # int/float -> str
```

### 3. Giải thích từng thành phần
- `float(x)`: chuyển thành số thực. Chấp nhận cả `"65"` (ra `65.0`) lẫn `"65.5"` (ra `65.5`) và số âm `"-3.5"`. Dùng cho **cân nặng, chiều cao, điểm thi, nhiệt độ**.
- `int(x)`: chuyển thành số nguyên. Dùng cho **kích thước file (`kich_thuoc`), cổng mạng (`PORT`)**. Lưu ý: `int("65.5")` sẽ **báo lỗi `ValueError`**!
- `str(x)`: chuyển số thành chuỗi (khi cần ghép bằng dấu `+`, dù dùng `f-string` tiện hơn nhiều).

### 4. Ví dụ đơn giản
```python
a = "12.5"
b = "4"
print(float(a) * int(b))   # 50.0
```

### 5. Ví dụ gần với đề thi
```python
# Kiểm tra ô cân nặng và chiều cao (Đề 01 - Câu 1)
can_nang_str = "65.5"
chieu_cao_str = "1.70"

can_nang = float(can_nang_str)
chieu_cao = float(chieu_cao_str)
print("BMI:", round(can_nang / (chieu_cao ** 2), 1))

# Đọc kích thước file từ dòng tiêu đề TCP (Đề 02 - Câu 2)
kich_thuoc = int("200000")
print("Số khối 4096 byte tối đa:", (kich_thuoc + 4095) // 4096)
```

### 6. Lỗi thường gặp
- Gọi `int("8.5")` cho điểm thi → **báo lỗi `ValueError`**, vì điểm thi và nhiệt độ có thể là số thập phân! Luôn dùng `float()` cho cân nặng, chiều cao, điểm, nhiệt độ.
- Người dùng nhập dấu phẩy kiểu Việt Nam `"1,70"` vào ô chiều cao → `float("1,70")` gây `ValueError` (Python chỉ hiểu dấu chấm `.` cho số thập phân). Trong đề thi, cả 3 đề đều dùng dấu chấm (vd `1.70`, `8.5`) và dấu phẩy để ngăn cách các phần tử.
- Quên bọc `float()` / `int()` trong `try/except` → chỉ cần người dùng gõ `"abc"` là chương trình sập ngay.

### 7. Bài tập nhỏ
Thử nghiệm trên Python xem các biểu thức sau trả về kết quả gì hay báo lỗi: `float("7")`, `float("7.5")`, `float(" 8.2 ")`, `int("200")`, `int("200.5")`, `float("abc")`.

---

## 2.8. Xử lý ngoại lệ `try` / `except`

### 1. Khái niệm
**Ngoại lệ** (*exception*) là lỗi xảy ra khi chương trình đang chạy (ví dụ: ép kiểu `"abc"` sang `float`, kết nối tới server chưa bật, server tắt đột ngột giữa chừng). Nếu không bắt lại, Python sẽ **dừng chương trình** và in ra cả màn hình chữ đỏ (*traceback*).

Khối `try / except` giúp chương trình **"đỡ cú ngã" một cách lịch sự**: hiện thông báo đúng yêu cầu đề thi và tiếp tục hoạt động (hoặc thoát gọn).

### 2. Cú pháp
```python
try:
    # đoạn code CÓ THỂ gây lỗi
except TenLoiCuThe:
    # cách xử lý khi gặp đúng lỗi đó
except Exception as e:
    # (tùy chọn) bắt các lỗi còn lại nếu cần
finally:
    # (tùy chọn) luôn chạy dù có lỗi hay không (ví dụ đóng socket)
```

### 3. Giải thích từng thành phần
- `try:`: vùng bảo vệ. Python chạy các dòng trong này.
- `except TenLoi:`: chỉ chạy nếu trong `try` phát sinh đúng loại lỗi `TenLoi`. Các lỗi **hay gặp nhất trong 3 đề thi**:
  - `ValueError`: ép kiểu thất bại (`float("abc")`, `int("xyz")`) hoặc `split()` sai số phần tử.
  - `ConnectionRefusedError`: client gọi `connect()` khi **server chưa chạy** (bắt buộc bắt trong Đề 03 Câu 2!).
  - `OSError`: lỗi hệ thống/mạng chung — bao gồm **mất kết nối đột ngột**, `BrokenPipeError`, `ConnectionResetError` (vì chúng đều là lớp con của `OSError`!).
  - `FileNotFoundError`: đường dẫn file gửi không tồn tại (Đề 02 Câu 2).
- `finally:`: dùng để dọn dẹp tài nguyên (ví dụ `conn.close()`).

### 4. Ví dụ đơn giản
```python
chuoi = input("Nhập một số: ")
try:
    so = float(chuoi)
    print("Số bình phương là:", so ** 2)
except ValueError:
    print("Bạn nhập không phải là số!")
```

### 5. Ví dụ gần với đề thi
```python
# Ví dụ 1: Validate cân nặng, chiều cao (Đề 01 - Câu 1)
def kiem_tra_bmi(cn_str, cc_str):
    try:
        cn = float(cn_str)
        cc = float(cc_str)
    except ValueError:
        return "Cân nặng và chiều cao phải là số!"
    if not (0 <= cn <= 300):
        return "Cân nặng phải từ 0 đến 300!"
    if not (0.5 <= cc <= 2.5):
        return "Chiều cao phải từ 0.5 đến 2.5!"
    return f"Hợp lệ: BMI = {cn / cc**2:.1f}"

print(kiem_tra_bmi("abc", "1.7"))
print(kiem_tra_bmi("65", "1.7"))

# Ví dụ 2: Bắt lỗi mạng (Đề 03 - Câu 2)
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    sock.connect(("127.0.0.1", 65475))
    print("Đã kết nối!")
except ConnectionRefusedError:
    print("Không kết nối được tới server")
finally:
    sock.close()
```

### 6. Lỗi thường gặp
- Viết `except:` trống không ghi tên lỗi (dễ che giấu cả lỗi gõ sai tên biến `NameError` khiến bạn không hiểu tại sao code không chạy!). **Chỉ bắt đúng loại lỗi mình cần** (`ValueError`, `ConnectionRefusedError`, `OSError`).
- Bọc `try` quá rộng (bọc cả trăm dòng code) → khó biết dòng nào gây lỗi.
- Trong phòng thi, quên bắt `ConnectionRefusedError` ở Client Đề 03 hoặc quên bắt `OSError` khi đứt kết nối → bị trừ ngay 1,0–1,25 điểm.

### 7. Bài tập nhỏ
Viết đoạn code hỏi người dùng nhập 2 số `a`, `b` rồi tính `a / b`. Dùng `try/except` bắt riêng hai lỗi: nhập chữ (`ValueError`) và chia cho 0 (`ZeroDivisionError`), in ra thông báo tiếng Việt dễ hiểu cho từng lỗi.

---

## 2.9. Làm tròn số bằng `round()` và định dạng số

### 1. Khái niệm
Trong máy tính, phép chia số thực như `65 / (1.70 ** 2)` cho ra `22.49134948096886` rất xấu. Cả Đề 01 (BMI) và Đề 03 (Nhiệt độ) đều yêu cầu **làm tròn 1 chữ số thập phân** (ví dụ `22.5`, `86.0`).

### 2. Cú pháp
```python
so_tron = round(gia_tri, so_chu_so_thap_phan)
chuoi_dep = f"{so_tron:.1f}"
```

### 3. Giải thích từng thành phần
- `round(22.4913, 1)` → trả về số thực `22.5`.
- `round(86.0000, 1)` → trả về `86.0`.
- `f"{val:.1f}"` → **luôn đảm bảo in ra đúng 1 chữ số sau dấu chấm**, ví dụ `86` sẽ thành `"86.0"`, `22.5` thành `"22.5"`. Dùng cả trong `Label`, `ax.text()` trên đầu cột BMI.

### 4. Ví dụ đơn giản
```python
x = 16.86046511627907
print("Gốc:", x)
print("round(x, 1):", round(x, 1))
print("f-string .1f:", f"{x:.1f}")
```

### 5. Ví dụ gần với đề thi
```python
# Kiểm chứng đúng dữ liệu mẫu Đề 01 (Hình 1)
mau_bmi = [("An", 65, 1.70), ("Bình", 50, 1.72), ("Cường", 80, 1.68), ("Dung", 95, 1.65)]
for ten, cn, cc in mau_bmi:
    bmi = round(cn / (cc ** 2), 1)
    print(f"{ten}: BMI = {bmi:.1f}")

# Kiểm chứng đúng dữ liệu mẫu Đề 03 (Hình 1)
c_list = [28, 30, 31, 33, 32, 29, 27]
f_list = [round(c * 9 / 5 + 32, 1) for c in c_list]
print("Sau khi đổi °C → °F:", f_list)
```

### 6. Lỗi thường gặp
- Lưu ý: `round(22.49, 1)` trả về **số** (`float`) còn `f"{22.49:.1f}"` trả về **chuỗi** (`str`). Không thể lấy chuỗi `"22.5"` đi vẽ cột `ax.bar()` được! Hãy giữ `list` là số `float`, chỉ dùng `f"{...:.1f}"` lúc hiển thị lên `Label` hoặc `ax.text()`.
- Trong biểu đồ tròn `ax.pie()`, Đề 02 Hình 1 hiện `30%`, `20%` (không có phần thập phân) → dùng `autopct="%1.0f%%"`, không dùng `round` thủ công cho lát bánh.

### 7. Bài tập nhỏ
Tính và in kết quả chuyển đổi các nhiệt độ `[0, 25, 37, 100]` từ `°C` sang `°F`, làm tròn 1 chữ số thập phân.

---

## 2.10. Các phép tính thống kê cơ bản: `sum()`, `max()`, `min()`, `len()`

### 1. Khái niệm
Python tích hợp sẵn 4 hàm tính toán siêu nhanh trên danh sách số — bạn **không cần** viết vòng lặp tính tổng hay tìm max/min thủ công.

### 2. Cú pháp
```python
tong = sum(ds)
lon_nhat = max(ds)
nho_nhat = min(ds)
so_phan_tu = len(ds)
trung_binh = sum(ds) / len(ds)
```

### 3. Giải thích từng thành phần
- `sum(ds)`: cộng toàn bộ phần tử trong danh sách `ds`.
- `max(ds)`: trả về giá trị lớn nhất trong `ds` (ngoài ra còn dùng `max(ds_bmi) * 1.15` để nâng trần trục y biểu đồ cột BMI cho số không bị chạm khung trên!).
- `min(ds)`: trả về giá trị nhỏ nhất; đồng thời `min(4096, con_lai)` được dùng trong **Đề 02 Câu 2** để không đọc lố số byte của file!
- `len(ds)`: trả về số phần tử của `ds`.

### 4. Ví dụ đơn giản
```python
diem = [8.5, 7.0, 9.0, 4.5, 6.0]
print("Tổng:", sum(diem))
print("Cao nhất:", max(diem))
print("Thấp nhất:", min(diem))
print("Số phần tử:", len(diem))
print("Trung bình:", round(sum(diem) / len(diem), 1))
```

### 5. Ví dụ gần với đề thi
```python
# Kết quả đúng như Hình 1 Đề 03
f_list = [82.4, 86.0, 87.8, 91.4, 89.6, 84.2, 80.6]
tb = round(sum(f_list) / len(f_list), 1)
cao_nhat = round(max(f_list), 1)
thap_nhat = round(min(f_list), 1)
print(f"Trung bình: {tb:.1f} °F; cao nhất: {cao_nhat:.1f} °F; thấp nhất: {thap_nhat:.1f} °F")
```

### 6. Lỗi thường gặp
- Gọi `sum(ds) / len(ds)` khi `ds` rỗng (`[]`) → `ZeroDivisionError`. Luôn kiểm tra dữ liệu không rỗng trước khi tính!
- Gọi `max([])` hoặc `min([])` khi danh sách rỗng → `ValueError: max() arg is an empty sequence`.
- Vô tình đặt tên biến trùng tên hàm có sẵn như `sum = 0` hoặc `max = 10` → sau đó gọi `sum(ds)` sẽ báo lỗi `TypeError: 'int' object is not callable`! Hãy đặt tên tiếng Việt như `tong`, `lon_nhat`, `nho_nhat`.

### 7. Bài tập nhỏ
Cho danh sách nhiệt độ `°F`: `[82.4, 86.0, 87.8, 91.4, 89.6, 84.2, 80.6]`. Tính ngược lại sang `°C` (làm tròn 1 chữ số) rồi in trung bình, cao nhất, thấp nhất kèm đơn vị `°C`.

---

## 2.11. Xử lý dữ liệu nhập từ `input()` và `Entry.get()`

### 1. Khái niệm
Trong 3 đề thi, chương trình lấy dữ liệu người dùng từ **3 nguồn**:
1. `Entry.get()` — trong các bài giao diện Tkinter (Câu 1 cả 3 đề).
2. `input()` — trong các bài dòng lệnh Client/Server TCP (Đề 01 C2, Đề 03 C2).
3. `sys.argv` — tham số dòng lệnh khi chạy script (IP server hoặc đường dẫn file ở Câu 2 cả 3 đề). *(Sẽ học kỹ ở Chương 5 và 7.)*

Điểm chung lớn nhất: **cả `Entry.get()` và `input()` đều luôn trả về kiểu `str`**, và người dùng luôn có thể nhập sai!

### 2. Cú pháp
```python
# Từ console (terminal)
van_ban = input("Lời nhắc: ").strip()

# Từ ô nhập Tkinter (Entry)
van_ban = entry.get().strip()
```

### 3. Giải thích từng thành phần
- `input("Lời nhắc: ")`: tạm dừng chương trình chờ người dùng gõ và nhấn **Enter**; trả về chuỗi **không chứa ký tự xuống dòng `\n`**. (Lưu ý: `input()` là hàm **chặn** — *blocking call*, chương trình sẽ đứng chờ ở dòng này cho tới khi bạn bấm Enter.)
- `entry.get()`: lấy toàn bộ chữ đang có trong ô `Entry`, trả về ngay lập tức dưới dạng `str`.
- `.strip()`: luôn gắn `.strip()` ngay sau `.get()` hoặc `input()` để loại bỏ dấu cách vô tình ở 2 đầu.

### 4. Ví dụ đơn giản
```python
chuoi = input("Nhập các số cách nhau bởi dấu phẩy: ").strip()
if not chuoi:
    print("Bạn chưa nhập gì!")
else:
    print("Chuỗi hợp lệ để tách:", chuoi.split(","))
```

### 5. Ví dụ gần với đề thi
```python
# Quy trình 5 bước chuẩn để validate dãy điểm (Đề 02 - Câu 1)
def doc_day_diem(chuoi_entry):
    chuoi = chuoi_entry.strip()
    if not chuoi:                          # Bước 1: không để trống
        return None, "Vui lòng nhập dãy điểm!"

    ds_diem = []
    for muc in chuoi.split(","):           # Bước 2: tách dấu phẩy
        muc = muc.strip()
        if not muc:                        # Bước 3: chặn trường hợp "8, , 9"
            return None, "Dãy điểm chứa phần tử rỗng!"
        try:
            diem = float(muc)              # Bước 4: ép kiểu float
        except ValueError:
            return None, f"'{muc}' không phải là số!"
        if not (0 <= diem <= 10):          # Bước 5: kiểm tra miền [0, 10]
            return None, f"Điểm {diem} phải nằm trong đoạn 0 đến 10!"
        ds_diem.append(diem)

    return ds_diem, None

for test in ["", "8, , 9", "8, abc, 9", "8, 11, 9", "8.5, 7, 9, 4.5, 6, 7.5, 5.5, 8, 3, 6.5"]:
    ds, err = doc_day_diem(test)
    print(f"{test!r:48} -> ds={ds}, err={err}")
```

### 6. Lỗi thường gặp
- Không chặn chuỗi có dấu phẩy thừa ở cuối như `"8, 9,"` → `split(",")` tạo ra `["8", " 9", ""]`, nếu không kiểm tra `if not muc:` sẽ báo lỗi khó hiểu hoặc xử lý sai.
- Gọi `float(input(...))` thẳng mà không `try/except` → gõ chữ bị sập.
- Nhầm `"q"` và `""` trong bài Chat: người dùng bấm Enter rỗng không được gửi, cũng không được thoát.

### 7. Bài tập nhỏ
Viết hàm `doc_nhiet_do_7_ngay(chuoi)` kiểm tra người dùng nhập **đúng 7 số thực** (có thể là số âm như `-5.5` hoặc số dương `33`), trả về `(ds_7_so, None)` nếu đúng hoặc `(None, thong_bao_loi)` nếu sai.

---

> **Tóm tắt nhanh Chương 2:** Nắm chắc 5 bước vàng khi xử lý dữ liệu: **`strip()` → kiểm tra rỗng → `split()` (nếu có) → `try/except float()` → kiểm tra miền giá trị**. Bước tiếp theo: học cách dựng cửa sổ giao diện ở [02_TKINTER.md](./02_TKINTER.md)!

---

# Chương 3. Tkinter từ cơ bản đến hoàn chỉnh

**Tkinter** là thư viện làm giao diện đồ họa (**GUI** — *Graphical User Interface*) có sẵn trong Python, không cần cài thêm trên Windows (Linux có thể cần `sudo apt install python3-tk`).

Mọi **Câu 1** của cả 3 đề thi đều yêu cầu xây dựng cửa sổ bằng Tkinter. Tin tốt là bạn **chỉ cần nắm đúng ~10 thành phần cốt lõi** là đủ làm mọi đề!

---

## 3.1. Cửa sổ gốc: `Tk()` và `mainloop()`

- **Widget** (*thành phần giao diện*): là mọi thứ nhìn thấy trên cửa sổ — nhãn chữ, ô nhập, nút bấm, khung, thanh menu...
- `tk.Tk()`: tạo cửa sổ chính của ứng dụng.
- `root.title("...")`: đặt tiêu đề trên thanh trên cùng của cửa sổ.
- `root.mainloop()`: bật **vòng lặp sự kiện** (*event loop*) — giữ cho cửa sổ mở mãi và lắng nghe từng cú click chuột, từng phím gõ của người dùng.

> **Lưu ý sống còn:** Mọi code tạo widget phải đặt **trước** `root.mainloop()`. Dòng nào đặt **sau** `root.mainloop()` sẽ không chạy cho tới khi bạn đóng cửa sổ!

```python
import tkinter as tk

root = tk.Tk()
root.title("Cửa sổ đầu tiên của tôi")
root.geometry("400x200")  # rộng 400px, cao 200px (tùy chọn)

root.mainloop()
```

---

## 3.2. Ví dụ độc lập cho từng widget xuất hiện trong 3 đề

### 3.2.1. `Label` — Nhãn hiển thị chữ

Dùng để ghi tên ô nhập (như `"Họ tên"`, `"Dãy điểm:"`) hoặc hiển thị kết quả tính toán (như `"BMI = 22.5 (Bình thường)"`).

```python
import tkinter as tk

root = tk.Tk()
root.title("Ví dụ Label")

lbl_huong_dan = tk.Label(root, text="Chào mừng đến với Tkinter!")
lbl_huong_dan.pack(pady=10)

lbl_kq = tk.Label(root, text="Kết quả: chưa tính", fg="blue", font=("Arial", 12, "bold"))
lbl_kq.pack(pady=10)

# Cách thay đổi nội dung Label sau khi đã tạo: dùng .config(text=...)
lbl_kq.config(text="Kết quả: BMI = 22.5 (Bình thường)")

root.mainloop()
```
- `text="..."`: chữ hiển thị.
- `fg="blue"`: màu chữ (*foreground*).
- `.config(text="...")`: cập nhật chữ của Label đang hiển thị trên cửa sổ (cực kỳ hay dùng khi bấm nút!).

### 3.2.2. `Entry` — Ô nhập một dòng

Gồm 3 phương thức bắt buộc nhớ:
- `entry.get()`: lấy chuỗi người dùng đã gõ (luôn là `str`).
- `entry.delete(0, tk.END)`: xóa sạch toàn bộ nội dung trong ô (từ vị trí `0` đến hết `tk.END`).
- `entry.insert(0, "...")`: điền sẵn chữ mẫu vào ô từ vị trí `0` (rất tiện khi demo hoặc gợi ý dữ liệu).

```python
import tkinter as tk

root = tk.Tk()
root.title("Ví dụ Entry")

entry = tk.Entry(root, width=30)
entry.pack(padx=15, pady=10)
entry.insert(0, "8.5, 7, 9")  # điền sẵn dữ liệu mẫu

def lay_va_xoa():
    noi_dung = entry.get().strip()
    print("Bạn đã nhập:", noi_dung)
    entry.delete(0, tk.END)   # xóa sạch ô nhập (giống yêu cầu Đề 01 - BMI)

tk.Button(root, text="Lấy & Xóa", command=lay_va_xoa).pack(pady=5)

root.mainloop()
```

> **Phân biệt nhanh:** `entry.delete(0, tk.END)` dùng trong Đề 01 (tính xong xóa ô nhập để nhập người tiếp theo). Còn `entry.insert(0, "...")` hữu ích khi bạn muốn test nhanh hoặc điền giá trị mặc định.

### 3.2.3. `Button` và tham số `command`

Nút bấm để kích hoạt hành động khi người dùng click chuột.

```python
import tkinter as tk

root = tk.Tk()
root.title("Ví dụ Button")

def khi_bam_nut():
    lbl.config(text="Bạn vừa bấm nút!")

# ĐÚNG: truyền TÊN HÀM, KHÔNG CÓ dấu ngoặc ()
btn = tk.Button(root, text="Bấm vào tôi", command=khi_bam_nut)
btn.pack(pady=10)

lbl = tk.Label(root, text="Chưa bấm")
lbl.pack(pady=10)

root.mainloop()
```

### 3.2.4. `Radiobutton` và `StringVar` (Xuất hiện trong Đề 03 — Chuyển đổi nhiệt độ)

**`Radiobutton`** là nút tròn cho phép người dùng **chọn đúng 1 trong nhiều tùy chọn**. Để các nút tròn biết chúng thuộc cùng một nhóm (bấm nút này thì nút kia tự bỏ chọn), chúng phải dùng **chung một biến `StringVar`**.

- `tk.StringVar(value="C_to_F")`: biến đặc biệt của Tkinter lưu giá trị chuỗi đang được chọn (và đặt lựa chọn **mặc định** là `"C_to_F"`).
- `var.get()`: đọc xem đang chọn lựa chọn nào.
- `var.set("F_to_C")`: đổi lựa chọn bằng code.

```python
import tkinter as tk

root = tk.Tk()
root.title("Ví dụ Radiobutton")

# Biến dùng chung cho 2 nút chọn chiều đổi
chieu_doi = tk.StringVar(value="C_to_F")

rb1 = tk.Radiobutton(root, text="°C → °F", variable=chieu_doi, value="C_to_F")
rb2 = tk.Radiobutton(root, text="°F → °C", variable=chieu_doi, value="F_to_C")
rb1.pack(anchor="w", padx=20)
rb2.pack(anchor="w", padx=20)

lbl = tk.Label(root, text="Đang chọn: C_to_F")
lbl.pack(pady=10)

def xem_lua_chon():
    lbl.config(text=f"Đang chọn: {chieu_doi.get()}")

tk.Button(root, text="Kiểm tra", command=xem_lua_chon).pack(pady=5)

root.mainloop()
```
- **Bẫy thường gặp:** Nếu quên đặt `value=` khác nhau cho 2 `Radiobutton`, khi bấm 1 cái cả 2 sẽ sáng cùng lúc!

### 3.2.5. `Menu` và `Menu.add_command()` (Xuất hiện trong Đề 02 — Thống kê điểm thi)

Trong Đề 02, đề ghi rõ: **"(không dùng Button: các chức năng đặt trong menu, xử lý bằng tham số command)"**.

Cấu trúc tạo thanh Menu có 3 lớp:
1. `menubar = tk.Menu(root)` — thanh menu ngang trên cùng cửa sổ.
2. `menu_tep = tk.Menu(menubar, tearoff=0)` — menu con thả xuống (nhớ `tearoff=0` để không hiện đường gạch đứt rời xấu xí ở đầu menu!).
3. `menu_tep.add_command(label="...", command=ten_ham)` — thêm từng mục lệnh.
4. `menubar.add_cascade(label="Tệp", menu=menu_tep)` — gắn menu con lên thanh ngang.
5. `root.config(menu=menubar)` — gắn thanh menu vào cửa sổ chính.

```python
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Ví dụ Menu")
root.geometry("350x180")

def chuc_nang_thong_ke():
    messagebox.showinfo("Thông báo", "Bạn vừa chọn Tệp → Thống kê")

def chuc_nang_tro_giup():
    messagebox.showinfo("Cách xếp loại", "Giỏi >= 8; Khá >= 6.5; TB >= 5; Yếu < 5")

menubar = tk.Menu(root)

menu_tep = tk.Menu(menubar, tearoff=0)
menu_tep.add_command(label="Thống kê", command=chuc_nang_thong_ke)
menu_tep.add_separator()  # đường kẻ ngang ngăn cách (tùy chọn)
menu_tep.add_command(label="Thoát", command=root.destroy)
menubar.add_cascade(label="Tệp", menu=menu_tep)

menu_giup = tk.Menu(menubar, tearoff=0)
menu_giup.add_command(label="Cách xếp loại", command=chuc_nang_tro_giup)
menubar.add_cascade(label="Trợ giúp", menu=menu_giup)

root.config(menu=menubar)
tk.Label(root, text="Hãy nhấn vào menu Tệp hoặc Trợ giúp phía trên!").pack(pady=40)

root.mainloop()
```
*(Chú ý: `root.destroy` không có dấu `()` vì cũng là callback truyền cho `command`!)*

### 3.2.6. `Frame` và `LabelFrame` — Khung bố cục

- `Frame`: cái hộp vô hình dùng để gom nhóm các widget (ví dụ khung trái chứa form, khung phải chứa biểu đồ).
- `LabelFrame`: giống `Frame` nhưng **có đường viền và tiêu đề ở góc trên trái** — đúng như hình mẫu cả 3 đề (`"Thông tin"`, `"Biểu đồ"`, `"Điểm thi (cách nhau bởi dấu phẩy)"`, `"Dữ liệu"`).

```python
import tkinter as tk

root = tk.Tk()
root.title("Ví dụ LabelFrame")

khung_trai = tk.LabelFrame(root, text="Thông tin", padx=10, pady=10)
khung_trai.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

khung_phai = tk.LabelFrame(root, text="Biểu đồ", padx=10, pady=10)
khung_phai.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

tk.Label(khung_trai, text="Đây là bên trái").pack()
tk.Label(khung_phai, text="Đây là chỗ đặt biểu đồ").pack(padx=60, pady=40)

root.mainloop()
```

### 3.2.7. `messagebox` — Hộp thoại thông báo

Phải import **riêng** bằng `from tkinter import messagebox` (chỉ viết `import tkinter as tk` thì đôi khi không gọi được `tk.messagebox`!).

- `messagebox.showerror("Tiêu đề", "Nội dung lỗi")`: hộp thoại báo lỗi màu đỏ (bắt buộc khi validate sai ở cả 3 đề!).
- `messagebox.showinfo("Tiêu đề", "Nội dung thông tin")`: hộp thoại thông tin màu xanh (bắt buộc trong menu `"Cách xếp loại"` Đề 02 và nên dùng khi lưu ảnh thành công).

```python
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Ví dụ messagebox")

tk.Button(root, text="Báo lỗi", command=lambda: messagebox.showerror("Lỗi", "Dữ liệu không hợp lệ!")).pack(pady=5)
tk.Button(root, text="Thông tin", command=lambda: messagebox.showinfo("OK", "Đã lưu file thành công!")).pack(pady=5)

root.mainloop()
```

---

## 3.3. Bố trí giao diện: `grid()` vs `pack()`

Tkinter có 2 cách sắp xếp widget chính (trong phạm vi 3 đề):

| Tiêu chí | `pack()` | `grid()` |
| --- | --- | --- |
| Cách xếp | Xếp nối đuôi theo chiều dọc (`TOP`) hoặc ngang (`LEFT`/`RIGHT`) | Xếp theo **lưới hàng và cột** (`row=0, column=0`) |
| Nên dùng khi nào? | Chia khung lớn trái/phải, trên/dưới, đặt biểu đồ lấp đầy khung | Xếp form nhập liệu thẳng hàng (cột 0 là `Label`, cột 1 là `Entry`) |
| Tham số hay dùng | `side`, `fill`, `expand`, `padx`, `pady` | `row`, `column`, `columnspan`, `sticky`, `padx`, `pady` |

### Quy tắc vàng chống treo/lỗi giao diện:
> **KHÔNG ĐƯỢC trộn `pack()` và `grid()` trong cùng một container cha!**
>
> **Cách dùng ĐÚNG cực sạch:**
> - Trên `root`: dùng `pack()` để xếp 2 khung lớn `khung_trai` và `khung_phai` (hoặc `khung_tren` và `khung_duoi`).
> - **Bên trong** `khung_trai`: chỉ dùng `grid()` để xếp Label/Entry thẳng tắp.
> - **Bên trong** `khung_phai`: chỉ dùng `pack()` để đặt biểu đồ Matplotlib.

Giải thích các tham số thường dùng:
- `padx=10, pady=5`: khoảng cách lề ngoài theo chiều ngang / dọc (đơn vị pixel).
- `sticky="w"`: căn widget sát lề trái (*west*), `"e"` phải (*east*), `"ew"` kéo giãn ngang.
- `columnspan=2`: cho 1 widget (như Button hoặc Label kết quả) trải dài qua 2 cột của bảng `grid`.
- `fill=tk.BOTH, expand=True`: cho khung/biểu đồ tự giãn đầy phần diện tích còn trống của cửa sổ.

---

## 3.4. Giải thích cơ chế `command` callback

**Callback** (*hàm gọi lại*) là hàm bạn **đưa tên cho Tkinter giữ hộ**, để Tkinter *chỉ gọi nó khi có sự kiện xảy ra* (người dùng click nút hoặc chọn menu).

So sánh **SAI** vs **ĐÚNG**:

```python
def tinh_bmi():
    print("Đang tính BMI...")

# ❌ SAI — có dấu (): Python chạy hàm NGAY LÚC TẠO NÚT, và gán command=None!
# Bấm nút sau đó sẽ KHÔNG có chuyện gì xảy ra.
btn_sai = tk.Button(root, text="Tính", command=tinh_bmi())

# ✅ ĐÚNG — không có dấu (): truyền chính hàm đó cho Button giữ
btn_dung = tk.Button(root, text="Tính", command=tinh_bmi)
```

*(Nếu bắt buộc phải truyền tham số vào callback, bạn bọc bằng `lambda: ten_ham(tham_so)` — nhưng trong cả 3 đề thi, viết hàm không tham số như `def tinh_bmi():` luôn rõ ràng và dễ đọc nhất.)*

---

## 3.5. Luồng xử lý khi người dùng nhấn Button hoặc Menu

```mermaid
flowchart TD
    A["Khởi động app: tạo widget + gọi mainloop()"] --> B["Đứng chờ sự kiện của người dùng"]
    B -->|"Click Button / chọn Menu"| C["Tkinter gọi hàm callback"]
    C --> D["Đọc dữ liệu: entry.get().strip() / var.get()"]
    D --> E{"Dữ liệu hợp lệ?"}
    E -->|"Sai"| F["messagebox.showerror(...) và return sớm"]
    E -->|"Đúng"| G["Tính toán & lưu dữ liệu vào biến/list"]
    G --> H["Cập nhật giao diện: label.config(), entry.delete(), canvas.draw()"]
    F --> B
    H --> B
```

---

## 3.6. Ví dụ kết hợp nhiều widget (Form thu nhỏ)

Ví dụ này kết hợp `LabelFrame`, `Label`, `Entry`, `Radiobutton`, `StringVar`, `Button`, `grid()`, `pack()`, validate dữ liệu và `messagebox` — đúng chuẩn phong cách Câu 1 của đề thi!

```python
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Ví dụ kết hợp - Đổi tiền tệ")

khung = tk.LabelFrame(root, text="Nhập dữ liệu", padx=12, pady=10)
khung.pack(padx=15, pady=15)

# Dùng grid() bên trong LabelFrame
tk.Label(khung, text="Số tiền:").grid(row=0, column=0, sticky="w", pady=4)
entry_tien = tk.Entry(khung, width=20)
entry_tien.grid(row=0, column=1, padx=8, pady=4)

tk.Label(khung, text="Chiều đổi:").grid(row=1, column=0, sticky="w", pady=4)
chieu = tk.StringVar(value="USD_VND")
khung_radio = tk.Frame(khung)
khung_radio.grid(row=1, column=1, sticky="w", pady=4)
tk.Radiobutton(khung_radio, text="USD → VND", variable=chieu, value="USD_VND").pack(side=tk.LEFT)
tk.Radiobutton(khung_radio, text="VND → USD", variable=chieu, value="VND_USD").pack(side=tk.LEFT)

lbl_kq = tk.Label(khung, text="Chưa chuyển đổi", fg="blue")
lbl_kq.grid(row=3, column=0, columnspan=2, pady=8)

def chuyen_doi():
    # Bước 1: Đọc & kiểm tra rỗng
    chuoi = entry_tien.get().strip()
    if not chuoi:
        messagebox.showerror("Lỗi", "Vui lòng nhập số tiền!")
        return

    # Bước 2: Ép kiểu & kiểm tra miền giá trị
    try:
        so_tien = float(chuoi)
    except ValueError:
        messagebox.showerror("Lỗi", "Số tiền phải là số hợp lệ!")
        return
    if so_tien <= 0:
        messagebox.showerror("Lỗi", "Số tiền phải lớn hơn 0!")
        return

    # Bước 3: Tính toán & cập nhật giao diện
    ty_gia = 25000
    if chieu.get() == "USD_VND":
        kq = so_tien * ty_gia
        lbl_kq.config(text=f"{so_tien:,.1f} USD = {kq:,.0f} VND")
    else:
        kq = so_tien / ty_gia
        lbl_kq.config(text=f"{so_tien:,.0f} VND = {kq:,.2f} USD")

tk.Button(khung, text="Chuyển đổi", command=chuyen_doi).grid(row=2, column=0, columnspan=2, pady=6)

root.mainloop()
```

---

## 3.7. Tóm tắt quy trình validate & cập nhật giao diện

Mỗi khi viết hàm callback cho Câu 1, cứ lặp đúng **4 bước**:
1. **Đọc dữ liệu**: `.get().strip()` cho `Entry`, `.get()` cho `StringVar`.
2. **Validate (sai thì thoát sớm)**: kiểm tra rỗng → `split()` nếu là dãy → `try/except float()` → kiểm tra khoảng giá trị/số lượng. Sai chỗ nào gọi `messagebox.showerror("Lỗi", "...")` rồi `return`.
3. **Tính toán**: thực hiện công thức, `round(..., 1)`, xếp loại, tính `sum`/`max`/`min`.
4. **Cập nhật UI**: `lbl_kq.config(text=...)`, xóa ô nhập (nếu đề yêu cầu) bằng `entry.delete(0, tk.END)`, và vẽ lại biểu đồ (xem Chương 4).

---

## 3.8. Bài tập nhỏ tự luyện

1. Sửa ví dụ kết hợp ở mục 3.6: sau khi bấm "Chuyển đổi" thành công, tự động xóa trống ô `entry_tien`.
2. Tạo một cửa sổ **không có Button**, chỉ có thanh Menu gồm `"Tính"` → `"Chào"` (hiện `messagebox.showinfo` chào tên trong `Entry`) và `"Thoát"` (`root.destroy`).
3. Cố tình thêm `()` vào sau `command=chuyen_doi()` để quan sát hiện tượng xảy ra khi chạy chương trình.

Tiếp theo: nhúng biểu đồ đẹp lung linh vào cửa sổ Tkinter trong [03_MATPLOTLIB.md](./03_MATPLOTLIB.md)!

---

# Chương 4. Matplotlib và tích hợp Tkinter

**Matplotlib** là thư viện vẽ biểu đồ phổ biến nhất trong Python. Khi làm bài thi Tkinter + Matplotlib, bạn chỉ cần nhớ một hình ảnh ẩn dụ cực dễ hiểu:
- **`Figure`** (*tờ giấy vẽ*): khung chứa toàn bộ bức hình biểu đồ (quyết định kích thước `figsize=(rộng, cao)`).
- **`Axes`** (*hệ trục tọa độ vẽ lên tờ giấy*): nơi bạn thực sự gọi các lệnh `bar()`, `plot()`, `pie()`, `set_title()`, `set_ylabel()`.
- **`FigureCanvasTkAgg`** (*cầu nối*): biến tờ giấy `Figure` thành một widget của Tkinter để đặt lên cửa sổ!

> **Tại sao nên dùng `Figure()` + `fig.add_subplot(111)` thay vì `plt.show()`?**
> `plt.show()` sẽ bật ra một **cửa sổ Matplotlib riêng biệt**, không nhúng vào trong cửa sổ Tkinter. Còn dùng `Figure()` + `FigureCanvasTkAgg(fig, master=khung)` sẽ vẽ **ngay bên trong** cửa sổ Tkinter giống hệt hình mẫu cả 3 đề!

---

## 4.1. Khung chuẩn nhúng Matplotlib vào Tkinter (dùng chung cho cả 3 đề)

Hãy thuộc lòng đúng 6 dòng này — đề nào có biểu đồ cũng dùng y hệt:

```python
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

fig = Figure(figsize=(5.5, 4), dpi=100)  # 1. Tạo tờ giấy vẽ (5.5 x 4 inch, 100 dpi)
ax = fig.add_subplot(111)                # 2. Tạo 1 hệ trục tọa độ (1 hàng, 1 cột, ô thứ 1)

canvas = FigureCanvasTkAgg(fig, master=khung_bieu_do)  # 3. Gắn Figure vào Frame/LabelFrame
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True) # 4. Đặt lên cửa sổ bằng pack()

# Mỗi lần cập nhật biểu đồ với dữ liệu mới:
ax.clear()          # 5. Xóa sạch biểu đồ cũ (tránh vẽ đè)
# ... gọi ax.bar(...) hoặc ax.pie(...) hoặc ax.plot(...) ...
canvas.draw()       # 6. Ra lệnh vẽ lại lên cửa sổ!
```

> **Lưu ý:** Có thể dùng `fig.tight_layout()` trước `canvas.draw()` để tiêu đề và nhãn trục không bị cắt sát mép.

---

## 4.2. Biểu đồ cột (`bar`) — Dùng trong Đề 01 (BMI)

### a) Code chạy độc lập (không cần Tkinter)
```python
import matplotlib.pyplot as plt

ten = ["An", "Bình", "Cường", "Dung"]
bmi = [22.5, 16.9, 28.3, 34.9]
mau = ["C0", "C1", "C2", "C3"]  # Bảng màu mặc định giống Hình 1 Đề 01

fig, ax = plt.subplots(figsize=(5.5, 4))
x = list(range(len(ten)))
ax.bar(x, bmi, color=mau)

ax.set_xticks(x)
ax.set_xticklabels(ten)
ax.set_title("Chỉ số BMI đã tính")
ax.set_ylabel("BMI")
ax.set_ylim(0, max(bmi) * 1.15)  # Chừa 15% khoảng trống trên đầu để số không chạm viền

# Ghi số BMI (1 chữ số thập phân) ngay trên đầu mỗi cột
for i, gia_tri in enumerate(bmi):
    ax.text(i, gia_tri + 0.5, f"{gia_tri:.1f}", ha="center", va="bottom")

plt.tight_layout()
plt.show()
```

### b) Giải thích từng tham số quan trọng
- `ax.bar(x, bmi, color=mau)`: vẽ các cột tại vị trí `x` với chiều cao `bmi`.
  - **Vì sao dùng `x = range(len(ten))` thay vì truyền thẳng `ten`?** Nếu bạn nhập hai người cùng tên `"An"`, Matplotlib sẽ vẽ 2 cột đè lên đúng một vị trí `"An"`! Dùng chỉ số `0, 1, 2, 3` rồi gắn nhãn bằng `set_xticks(x)` + `set_xticklabels(ten)` giúp **mỗi lần tính luôn là 1 cột riêng biệt**.
- `color=[f"C{i % 10}" for i in range(len(bmi))]`: `"C0"`, `"C1"`, `"C2"`, `"C3"` là xanh dương, cam, xanh lá, đỏ — khớp đúng màu Hình 1 Đề 01; `% 10` giúp không bị lỗi nếu nhập hơn 10 người.
- `ax.text(i, gia_tri + 0.5, f"{gia_tri:.1f}", ha="center", va="bottom")`: viết chữ lên tọa độ `(x, y)`:
  - `ha="center"`: căn giữa theo chiều ngang ngay đỉnh cột.
  - `va="bottom"`: đáy chữ đặt tại tọa độ `y`, không đè lên đỉnh cột.
  - *(Ngoài `ax.text()`, có thể dùng `ax.annotate(f"{gia_tri:.1f}", xy=(i, gia_tri), xytext=(0, 3), textcoords="offset points", ha="center", va="bottom")` để chữ luôn cách đỉnh cột đúng 3 pixel bất kể tỉ lệ trục y lớn hay nhỏ!)*
- `ax.set_ylim(0, max(bmi) * 1.15)`: mở rộng trần trục y thêm 15% để con số `34.9` không bị cắt mất đỉnh.

### c) Code nhúng vào Tkinter & cập nhật khi thêm dữ liệu mới
```python
import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

root = tk.Tk()
root.title("Demo Bar Chart trong Tkinter")

ds_ten = ["An"]
ds_bmi = [22.5]

fig = Figure(figsize=(5, 3.8), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

def ve_lai_cot():
    ax.clear()
    x = list(range(len(ds_ten)))
    mau = [f"C{i % 10}" for i in range(len(ds_ten))]
    ax.bar(x, ds_bmi, color=mau)
    ax.set_xticks(x)
    ax.set_xticklabels(ds_ten)
    ax.set_title("Chỉ số BMI đã tính")
    ax.set_ylabel("BMI")
    ax.set_ylim(0, max(ds_bmi) * 1.15)
    for i, v in enumerate(ds_bmi):
        ax.text(i, v, f"{v:.1f}", ha="center", va="bottom")
    fig.tight_layout()
    canvas.draw()

def them_nguoi_mau():
    stt = len(ds_ten) + 1
    ds_ten.append(f"SV{stt}")
    ds_bmi.append(round(18 + stt * 2.3, 1))
    ve_lai_cot()

tk.Button(root, text="Thêm 1 cột mẫu", command=them_nguoi_mau).pack(pady=6)
ve_lai_cot()
root.mainloop()
```

### d) Lỗi thường gặp với `bar()`
- Quên `ax.clear()` → cột cũ và chữ số cũ bị chồng lên nhau đen sì.
- Quên `canvas.draw()` → list tăng thêm phần tử nhưng hình trên màn hình vẫn đứng im.
- Gọi `ax.text(..., str(v))` thay vì `f"{v:.1f}"` → số nguyên hiện `22` thay vì `22.0`, hoặc số lẻ dài ngoằng `22.49134`.
- Số trên đầu cột cao nhất bị chạm viền khung do quên `ax.set_ylim(0, max(ds_bmi) * 1.15)`.

---

## 4.3. Biểu đồ đường (`plot`) — Dùng trong Đề 03 (Nhiệt độ 7 ngày)

### a) Code chạy độc lập (không cần Tkinter)
```python
import matplotlib.pyplot as plt

ngay = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
nhiet_do_f = [82.4, 86.0, 87.8, 91.4, 89.6, 84.2, 80.6]

fig, ax = plt.subplots(figsize=(5.5, 4))
ax.plot(ngay, nhiet_do_f, marker="o", linestyle="-", color="C0")

ax.set_title("Nhiệt độ trong tuần (đổi C sang F)")
ax.set_ylabel("Nhiệt độ (°F)")
ax.set_ylim(min(nhiet_do_f) - 2, max(nhiet_do_f) + 2)  # Tùy chọn: tạo khoảng thở trên/dưới

plt.tight_layout()
plt.show()
```

### b) Giải thích từng tham số quan trọng
- `ax.plot(x, y, marker="o")`: nối các điểm `(x[i], y[i])` thành 1 đường liền.
  - `marker="o"`: vẽ chấm tròn tại mỗi ngày (yêu cầu bắt buộc trong Đề 03: *"có marker tròn tại mỗi điểm"*).
  - `linestyle="-"`: nét liền (mặc định).
  - `color="C0"`: màu xanh dương dịu mắt giống Hình 1 Đề 03.
- `ax.set_title(...)`: đặt tiêu đề biểu đồ.
- `ax.set_ylabel(...)`: đặt nhãn trục dọc ghi rõ đơn vị `°C` hoặc `°F`.
- `ax.set_xlabel(...)`: đặt nhãn trục ngang (nếu đề yêu cầu thêm).

### c) Code nhúng vào Tkinter & cập nhật khi đổi chiều chuyển đổi
```python
import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

root = tk.Tk()
root.title("Demo Line Chart trong Tkinter")

ngay = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
nhiet_c = [28, 30, 31, 33, 32, 29, 27]
chieu = tk.StringVar(value="C_to_F")

fig = Figure(figsize=(5, 3.6), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

def ve_duong():
    ax.clear()
    if chieu.get() == "C_to_F":
        gia_tri = [round(c * 9 / 5 + 32, 1) for c in nhiet_c]
        don_vi = "°F"
        tieu_de = "Nhiệt độ trong tuần (đổi C sang F)"
    else:
        gia_tri = [float(c) for c in nhiet_c]
        don_vi = "°C"
        tieu_de = "Nhiệt độ trong tuần (đổi F sang C)"

    ax.plot(ngay, gia_tri, marker="o", color="C0")
    ax.set_title(tieu_de)
    ax.set_ylabel(f"Nhiệt độ ({don_vi})")
    fig.tight_layout()
    canvas.draw()

khung = tk.Frame(root)
khung.pack(pady=6)
tk.Radiobutton(khung, text="°F", variable=chieu, value="C_to_F").pack(side=tk.LEFT)
tk.Radiobutton(khung, text="°C", variable=chieu, value="C_to_C").pack(side=tk.LEFT)
tk.Button(khung, text="Vẽ lại", command=ve_duong).pack(side=tk.LEFT, padx=10)

ve_duong()
root.mainloop()
```

### d) Lỗi thường gặp với `plot()`
- Quên `marker="o"` → chỉ hiện đường gấp khúc trơn, mất điểm tiêu chí chấm marker tròn.
- Bấm "Chuyển đổi" lần 2 quên `ax.clear()` → hai đường `°F` (80–90) và `°C` (27–33) vẽ chồng lên nhau!
- Truyền `x` và `y` không cùng số phần tử (vd `ngay` có 7 phần tử mà `y` chỉ có 6) → `ValueError`.

---

## 4.4. Biểu đồ tròn (`pie`) — Dùng trong Đề 02 (Thống kê điểm)

### a) Code chạy độc lập (không cần Tkinter)
```python
import matplotlib.pyplot as plt

nhan_goc = ["Giỏi", "Khá", "Trung bình", "Yếu"]
so_luong_goc = [3, 3, 2, 2]
mau_goc = ["tab:green", "tab:blue", "tab:orange", "tab:red"]

# Lọc bỏ xếp loại có 0 sinh viên (yêu cầu bắt buộc trong Đề 02!)
nhan_ve = []
so_luong_ve = []
mau_ve = []
for nhan, sl, mau in zip(nhan_goc, so_luong_goc, mau_goc):
    if sl > 0:
        nhan_ve.append(nhan)
        so_luong_ve.append(sl)
        mau_ve.append(mau)

tong = sum(so_luong_ve)

fig, ax = plt.subplots(figsize=(5, 4))
ax.pie(
    so_luong_ve,
    labels=nhan_ve,
    colors=mau_ve,
    autopct="%1.0f%%",
    startangle=90,
)
ax.axis("equal")  # Đảm bảo hình tròn không bị méo thành bầu dục!
ax.set_title(f"Tỉ lệ xếp loại ({tong} sinh viên)")

plt.tight_layout()
plt.show()
```

### b) Giải thích từng tham số quan trọng
- `so_luong_ve`: danh sách số lượng từng nhóm **đã lọc bỏ các số `0`**.
- `labels=nhan_ve`: gắn tên xếp loại ngay cạnh mỗi lát bánh (vd `"Giỏi"`, `"Khá"`...).
- `autopct="%1.0f%%"`: tự động tính và in phần trăm lên từng lát bánh.
  - `%1.0f` = số thực lấy 0 chữ số sau dấu phẩy (ra `30%`, `20%` — khớp Hình 1 Đề 02!).
  - `%%` = in ra dấu `%` (phải gõ 2 dấu `%` vì 1 dấu là ký hiệu định dạng).
  - *(Nếu muốn 1 chữ số thập phân như `33.3%`, đổi thành `autopct="%1.1f%%"`.)*
- `startangle=90`: xoay điểm bắt đầu lát đầu tiên lên đỉnh 12 giờ cho cân đối đẹp mắt.
- `ax.axis("equal")`: khóa tỉ lệ 2 trục x và y bằng nhau để hình tròn luôn tròn xoe.
- **Cách dùng chú thích (`legend`) nếu bạn muốn hiện hộp chú thích thay vì nhãn sát lát bánh:**
  ```python
  wedges, texts, autotexts = ax.pie(so_luong_ve, autopct="%1.0f%%", startangle=90)
  ax.legend(wedges, nhan_ve, title="Xếp loại", loc="best")
  ```
  *(Đề 02 chấp nhận "nhãn hoặc chú thích", nhưng dùng `labels=nhan_ve` là gọn nhất và giống hệt Hình 1 của đề!)*

### c) Code nhúng vào Tkinter & lưu ảnh bằng `savefig()`
```python
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

root = tk.Tk()
root.title("Demo Pie Chart + savefig")

fig = Figure(figsize=(5, 3.8), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

def ve_pie(sl_list):
    nhan = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    mau = ["tab:green", "tab:blue", "tab:orange", "tab:red"]
    nhan_loc = [n for n, s in zip(nhan, sl_list) if s > 0]
    sl_loc = [s for s in sl_list if s > 0]
    mau_loc = [m for m, s in zip(mau, sl_list) if s > 0]

    ax.clear()
    ax.pie(sl_loc, labels=nhan_loc, colors=mau_loc, autopct="%1.0f%%", startangle=90)
    ax.axis("equal")
    ax.set_title(f"Tỉ lệ xếp loại ({sum(sl_loc)} sinh viên)")
    fig.tight_layout()
    canvas.draw()

def luu_anh():
    fig.savefig("demo_pie.png", dpi=100, bbox_inches="tight")
    messagebox.showinfo("Thông báo", "Đã lưu demo_pie.png")

khung = tk.Frame(root)
khung.pack(pady=6)
tk.Button(khung, text="Dữ liệu đủ 4 loại", command=lambda: ve_pie([3, 3, 2, 2])).pack(side=tk.LEFT, padx=5)
tk.Button(khung, text="Không có Yếu", command=lambda: ve_pie([5, 3, 2, 0])).pack(side=tk.LEFT, padx=5)
tk.Button(khung, text="Lưu ảnh", command=luu_anh).pack(side=tk.LEFT, padx=5)

ve_pie([3, 3, 2, 2])
root.mainloop()
```

### d) Lưu ảnh bằng `fig.savefig()`
- `fig.savefig("thongke.png")` lưu trực tiếp tờ giấy `Figure` ra file ảnh PNG trong thư mục hiện tại (đúng yêu cầu Đề 02: *"lưu ra thongke.png"*).
- **Mẹo phòng thi:** Dùng `fig.savefig(...)` thay vì `plt.savefig(...)`, vì khi nhúng Tkinter bằng `Figure()`, `plt` không hề biết đến tờ giấy `fig` của bạn → gọi `plt.savefig()` sẽ lưu ra **ảnh trắng tinh**!
- Thêm `bbox_inches="tight"` giúp ảnh lưu ra không bị mất chữ ở mép.

### e) Lỗi thường gặp với `pie()`
- Quên lọc bỏ mục có số lượng `0` → nhãn `"Yếu"` và `"0%"` bị vẽ đè lên ranh giới lát bên cạnh rất xấu và mất điểm!
- Viết `autopct="%1.0f%"` (chỉ có 1 dấu `%` ở cuối) → lỗi `ValueError`! Phải là `%%`.
- Quên `ax.axis("equal")` → hình tròn bị dẹt.
- Gọi `plt.savefig()` thay vì `fig.savefig()` → file `thongke.png` trắng trơn!

---

## 4.5. Bảng chọn nhanh loại biểu đồ cho phòng thi

| Đề bài nhắc tới... | Hàm Matplotlib | Tham số sống còn |
| --- | --- | --- |
| "biểu đồ cột", "so sánh từng người", "ghi số trên đầu cột" | `ax.bar()` | `range(len(...))`, `set_xticks`, `ax.text()`, `set_ylim()` |
| "biểu đồ đường", "biến động theo ngày/tháng", "marker tròn" | `ax.plot()` | `marker="o"`, `set_ylabel()` ghi đơn vị |
| "biểu đồ tròn", "tỉ lệ phần trăm", "bỏ mục không có ai" | `ax.pie()` | lọc `> 0`, `labels=...`, `autopct="%1.0f%%"`, `startangle=90`, `axis("equal")` |

---

## 4.6. Bài tập nhỏ tự luyện

1. Vẽ biểu đồ cột độc lập cho điểm trung bình 4 môn: `["Toán", "Lý", "Hóa", "Tin"]` với điểm `[7.5, 8.0, 6.5, 9.2]`, ghi số trên đầu cột.
2. Vẽ biểu đồ đường cho doanh thu 5 ngày `["T2", "T3", "T4", "T5", "T6"]`: `[12, 15, 11, 18, 20]` có marker tròn, lưu ra file `doanhthu.png`.
3. Vẽ biểu đồ tròn cho số lượng `[6, 0, 4, 0]` với nhãn `["Giỏi", "Khá", "Trung bình", "Yếu"]` — đảm bảo không hiện nhãn của `"Khá"` và `"Yếu"`.

Xong mặt trận Giao diện + Biểu đồ! Bây giờ sang mặt trận thứ 2: Lập trình mạng TCP ở [04_SOCKET_TCP.md](./04_SOCKET_TCP.md)!

---

# Chương 5. Socket TCP từ nền tảng

Lập trình mạng nghe có vẻ đáng sợ, nhưng bản chất chỉ giống như **gọi điện thoại**! Hiểu được phép ẩn dụ cuộc gọi này, bạn sẽ hiểu ngay toàn bộ Câu 2 của cả 3 đề thi.

---

## 5.1. Các khái niệm nền tảng

| Thuật ngữ | Nghĩa dễ hiểu | Ví dụ trong cuộc gọi điện thoại |
| --- | --- | --- |
| **IP** (*Internet Protocol address*) | Địa chỉ của một máy tính trên mạng | Số điện thoại của tòa nhà |
| **Port** (*cổng*, số nguyên `0–65535`) | Số hiệu của một **chương trình cụ thể** đang chạy trên máy đó | Số máy lẻ (ext) trong tòa nhà (`65471`, `65473`, `65475`) |
| **Server** (*máy chủ*) | Chương trình chạy **trước**, mở sẵn cổng và ngồi chờ ai đó kết nối tới | Tổng đài trực điện thoại |
| **Client** (*máy khách*) | Chương trình chạy **sau**, chủ động gọi tới đúng `(IP, Port)` của Server | Người bấm số gọi đến tổng đài |
| **Socket** (*ổ cắm mạng*) | "Chiếc điện thoại" mà Python tạo ra để gửi và nhận dữ liệu qua mạng | Máy điện thoại cầm tay của mỗi bên |
| **TCP** (`SOCK_STREAM`) | Giao thức truyền tin **tin cậy, đúng thứ tự, không mất gói** (giống cuộc gọi thông suốt hai chiều) | Đường dây điện thoại đang thông máy |

### Hai địa chỉ IP đặc biệt bạn BẮT BUỘC phân biệt:
- **`"127.0.0.1"`** (*localhost* — địa chỉ vòng lặp nội bộ): nghĩa là **"chính máy tính này"**. Dùng ở phía **Client** khi test cả Server lẫn Client trên cùng một máy tính.
- **`"0.0.0.0"`** (*tất cả địa chỉ IP của máy*): dùng ở phía **Server** trong `bind(("0.0.0.0", PORT))`. Nghĩa là Server chấp nhận kết nối đi tới qua **bất kỳ** card mạng nào (cả từ chính máy đó `127.0.0.1`, lẫn từ máy bạn bên cạnh cùng Wi-Fi/LAN!).

> **Mẹo nhớ nhanh:** Server luôn `bind(("0.0.0.0", PORT))` để đón mọi nơi. Client `connect(("127.0.0.1", PORT))` (hoặc IP lấy từ `sys.argv[1]`).

---

## 5.2. Bắt tay 3 bước TCP (*3-way handshake*) và vòng đời kết nối

Ở mức khái niệm, trước khi 2 chương trình truyền được chữ nào, TCP tự động thực hiện **bắt tay 3 bước** để chắc chắn cả hai bên đều sẵn sàng:
1. Client gửi **`SYN`**: *"Alo, bạn nghe được không?"*
2. Server trả **`SYN-ACK`**: *"Nghe rõ! Bạn nghe được tôi không?"*
3. Client trả **`ACK`**: *"Nghe rõ! Bắt đầu nói chuyện nhé!"*

Python lo toàn bộ 3 bước này bên trong `connect()` và `accept()`. Bạn chỉ cần nắm **vòng đời kết nối** trên sơ đồ sau:

```mermaid
sequenceDiagram
    participant S as Server (0.0.0.0:PORT)
    participant C as Client (127.0.0.1)

    Note over S: Chạy trước!
    S->>S: socket() -> setsockopt(SO_REUSEADDR)
    S->>S: bind(("0.0.0.0", PORT))
    S->>S: listen()
    S->>S: accept() [ĐỨNG CHỜ...]

    Note over C: Chạy sau!
    C->>C: socket()
    C->>S: connect((HOST, PORT)) [Bắt tay 3 bước TCP]
    Note over S: accept() trả về (conn, addr)

    C->>S: sendall(b"Xin chào")
    S->>S: recv(4096) -> b"Xin chào"
    S->>C: sendall(b"OK")
    C->>C: recv(4096) -> b"OK"

    C->>S: close()
    S->>S: recv(4096) trả về b"" (biết client đã ngắt!)
    S->>S: conn.close()
```

---

## 5.3. Giải thích từng phương thức Socket

### Phía Server (7 bước quen thuộc)
1. **`server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)`**
   - `AF_INET`: dùng địa chỉ IPv4 (dạng `x.x.x.x` như `127.0.0.1`).
   - `SOCK_STREAM`: dùng giao thức **TCP**.
2. **`server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)`** *(rất nên thêm!)*
   - Cho phép chạy lại Server ngay lập tức sau khi tắt, tránh lỗi `OSError: Address already in use` trong phòng thi.
3. **`server.bind(("0.0.0.0", PORT))`**
   - Gắn socket của Server vào cổng `PORT` (chú ý là **một cặp tuple** gồm 2 dấu ngoặc `(("0.0.0.0", PORT))`!).
4. **`server.listen()`**
   - Mở "tổng đài" ở chế độ lắng nghe chờ kết nối đến.
5. **`conn, addr = server.accept()`**
   - Hàm **chặn** (*blocking*): đứng chờ cho đến khi có một Client kết nối tới.
   - Khi có Client, trả về **2 thứ**:
     - `conn`: một socket **mới tinh dành riêng** cho Client vừa vào (dùng `conn.recv()` và `conn.sendall()`, **KHÔNG** dùng `server.recv()`!).
     - `addr`: tuple `('127.0.0.1', 50630)` gồm IP và cổng tạm của Client đó.
6. **`data = conn.recv(4096)`** / **`conn.sendall(b"...")`**
   - `recv(4096)`: nhận **tối đa** 4096 byte (không đảm bảo sẽ nhận đủ đúng 4096 byte!).
   - **Điểm cực quan trọng:** khi bên kia đóng kết nối bình thường, `recv()` trả về **chuỗi byte rỗng `b""`** (không phải lỗi!).
   - `sendall(bytes_data)`: gửi **toàn bộ** dữ liệu `bytes_data` đi hết mới thôi (an toàn hơn `send()`, vì `send()` đôi khi chỉ gửi được một phần khi dữ liệu lớn!).
7. **`conn.close()`** và **`server.close()`**
   - Đóng kết nối để giải phóng cổng và tài nguyên.

### Phía Client (4 bước siêu gọn)
1. `client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)`
2. `client.connect((HOST, PORT))` — kết nối tới Server (bắt `ConnectionRefusedError` nếu Server chưa bật).
3. `client.sendall(...)` / `client.recv(4096)` — gửi và nhận `bytes`.
4. `client.close()` — cúp máy.

### Lấy địa chỉ IP từ dòng lệnh bằng `sys.argv`
Cả 3 đề Câu 2 đều dùng `sys.argv[1]`:
```python
import sys

# Nếu chạy: python client.py 192.168.1.10  -> sys.argv = ["client.py", "192.168.1.10"] -> len == 2
# Nếu chạy: python client.py               -> sys.argv = ["client.py"]                 -> len == 1
HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
```
- `sys.argv[0]` luôn là tên file đang chạy.
- `sys.argv[1]` là tham số đầu tiên người dùng gõ sau tên file (ở Đề 01 và 03 là IP server; ở Đề 02 là đường dẫn file cần gửi).

---

## 5.4. Truyền dữ liệu `bytes`, UTF-8 và tiếng Việt có dấu

Đường dây mạng **không biết** chữ cái tiếng Việt là gì — nó chỉ truyền được **dãy byte** (các con số `0` đến `255`).
- Trước khi gửi chữ: `"Xin chào Việt Nam".encode("utf-8")` → biến `str` thành `bytes`.
- Sau khi nhận byte: `data.decode("utf-8")` → biến `bytes` ngược lại thành `str`.

Thử chạy đoạn này để tận mắt thấy 1 chữ tiếng Việt có dấu tốn nhiều hơn 1 byte:
```python
chuoi = "Xin chào!"
du_lieu_byte = chuoi.encode("utf-8")
print("Số ký tự:", len(chuoi))        # 9
print("Số byte UTF-8:", len(du_lieu_byte))  # 10 (chữ 'à' tốn 2 byte!)
print("Nội dung byte:", du_lieu_byte)
print("Giải mã lại:", du_lieu_byte.decode("utf-8"))
```

> **Lưu ý phòng thi:** Đề 01 và 03 yêu cầu rõ tiếng Việt có dấu hiển thị đúng → **luôn ghi rõ `"utf-8"`** ở cả `.encode("utf-8")` và `.decode("utf-8")`. Với file nhị phân (ảnh `.jpg`, `.pdf`, `.zip`) thì **KHÔNG** `encode`/`decode` — đọc và gửi thẳng `bytes`!

---

## 5.5. Bản chất sống còn: TCP là **luồng byte** (*byte stream*)

Đây là hiểu lầm **lớn nhất** của người mới học mạng:

> **TCP KHÔNG tự chia ranh giới giữa các tin nhắn!**

Hãy tưởng tượng TCP giống **một ống nước liên tục**, không phải những chiếc phong bì riêng lẻ:
- Nếu bên gửi gọi `sendall(b"anh.jpg|200000\n")` rồi ngay lập tức gọi `sendall(du_lieu_anh)`:
  - Bên nhận gọi `recv(1024)` **có thể** nhận được **cả** `"anh.jpg|200000\n"` **lẫn** 1009 byte đầu tiên của bức ảnh dính liền nhau!
- Ngược lại, nếu bên gửi gọi `sendall(10000_byte)`:
  - Bên nhận gọi `recv(4096)` **có thể** chỉ nhận được 1460 byte hoặc 2800 byte trong lần gọi đầu tiên!

Đó là lý do ở **Chương 7 (Truyền file)** bạn bắt buộc phải học cách **tự đặt quy ước** (dòng tiêu đề kết thúc bằng `\n` + đọc đúng `kich_thuoc` byte bằng vòng lặp `while con_lai > 0`).

---

## 5.6. Ví dụ TCP hoàn chỉnh (Echo Server & Client 1 tin nhắn)

Hãy lưu thành 2 file tạm để chạy thử trên 2 cửa sổ terminal!

**File 1: `demo_server.py`** (chạy TRƯỚC)
```python
import socket

HOST = "0.0.0.0"
PORT = 50000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()
print(f"Server đang chờ tại cổng {PORT}...")

conn, addr = server.accept()
print(f"Đã kết nối với {addr}")

try:
    while True:
        data = conn.recv(4096)
        if not data:  # b"" nghĩa là client đã đóng kết nối
            print("Client đã thoát.")
            break
        tin_nhan = data.decode("utf-8")
        print(f"Client gửi: {tin_nhan}")
        conn.sendall(f"Server đã nhận: {tin_nhan}".encode("utf-8"))
except OSError:
    print("Kết nối bị ngắt đột ngột.")
finally:
    conn.close()
    server.close()
```

**File 2: `demo_client.py`** (chạy SAU)
```python
import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = 50000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect((HOST, PORT))
    print("Đã kết nối! Gõ tin để gửi, gõ q để thoát.")
except ConnectionRefusedError:
    print("Không kết nối được tới server")
    client.close()
    sys.exit()

try:
    while True:
        msg = input("Bạn: ")
        if msg == "q":
            break
        if not msg.strip():
            continue
        client.sendall(msg.encode("utf-8"))
        phan_hoi = client.recv(4096)
        if not phan_hoi:
            print("Server đã đóng kết nối.")
            break
        print(phan_hoi.decode("utf-8"))
except OSError:
    print("Mất kết nối với server")
finally:
    client.close()
```

---

## 5.7. Các lỗi kết nối phổ biến & cách xử lý

| Hiện tượng / Lỗi | Nguyên nhân | Cách khắc phục |
| --- | --- | --- |
| `ConnectionRefusedError` | Chạy Client trước Server, hoặc sai số cổng `PORT` | Chạy Server trước; trong Client bắt `except ConnectionRefusedError:` |
| `OSError: Address already in use` | Cổng đó đang bị 1 tiến trình Server cũ giữ | Đóng terminal cũ hoặc thêm `SO_REUSEADDR` |
| `TypeError: a bytes-like object is required` | Quên `.encode("utf-8")` khi gọi `sendall()` | Luôn đổi `str` → `bytes` trước khi gửi |
| Server dùng `server.recv()` thay vì `conn.recv()` | Nhầm socket đón khách với socket nói chuyện riêng | `server` chỉ để `accept()`; gửi/nhận dùng `conn`! |
| Quên kiểm tra `if not data:` | Khi client tắt, `recv()` trả `b""` liên tục không ngừng → in trắng vô tận | Luôn có `if not data: break` |

---

## 5.8. Bài tập nhỏ tự luyện

1. Chạy `demo_server.py` và `demo_client.py` ở mục 5.6 trên 2 cửa sổ terminal. Thử gửi `"Xin chào Tiếng Việt có dấu: ă â đ ê ô ơ ư"`.
2. Tắt Server rồi chạy lại `demo_client.py` để xác nhận nó in `"Không kết nối được tới server"` chứ không văng traceback đỏ.
3. Thử mở thêm **terminal thứ 3** chạy thêm 1 `demo_client.py` nữa khi client thứ nhất vẫn đang nối — quan sát chuyện gì xảy ra! (Câu trả lời sẽ dẫn bạn thẳng sang [05_THREADING.md](./05_THREADING.md)!)

---

# Chương 6. Threading trong lập trình mạng

Nếu bạn đã làm bài tập 3 cuối Chương 5, bạn sẽ thấy ngay một vấn đề: **khi Server đang bận nói chuyện với Client 1, Client 2 gõ cửa không ai thèm nghe!**

Và trong bài **Chat 1-1** (Đề 01), nếu bạn không dùng luồng phụ, bạn phải **gõ 1 câu rồi đứng im chờ bạn kia trả lời** — không thể gõ liên tiếp 2 câu được! **Threading** (*đa luồng*) sinh ra để giải quyết đúng hai bài toán này.

---

## 6.1. Luồng (*Thread*) là gì?

- **Tiến trình** (*process*): là một chương trình Python đang chạy.
- **Luồng** (*thread*): là **một "nhân viên" chạy việc độc lập bên trong cùng chương trình đó**.
- Mặc định, mỗi chương trình Python chỉ có **1 nhân viên duy nhất**, gọi là **luồng chính** (*main thread*).
- Khi bạn gọi `threading.Thread(...)` rồi `.start()`, Python tuyển thêm một **luồng phụ** (*worker thread*) làm một việc khác **đồng thời** (*song song*) với luồng chính!

---

## 6.2. Tại sao KHÔNG THỂ chỉ dùng 1 luồng trong lập trình mạng?

Có 3 hàm trong Python là **hàm chặn** (*blocking call* — chương trình phải đứng yên chờ nó xong mới chạy xuống dòng dưới):
1. `input()` — đứng chờ bạn gõ phím Enter.
2. `conn.recv(4096)` — đứng chờ bên kia gửi dữ liệu tới.
3. `server.accept()` — đứng chờ một Client mới kết nối.

### Tình huống A — Chat 1-1 nói tự do (Đề 01 Câu 2)
Nếu chỉ có 1 luồng chạy tuần tự:
```python
while True:
    msg = input()            # <-- Bị KẸT ở đây chờ bạn gõ! Tin bạn kia gửi tới KHÔNG hiện lên được!
    sock.sendall(msg.encode("utf-8"))
    data = sock.recv(4096)   # <-- Bị KẸT ở đây chờ bạn kia trả lời! Bạn KHÔNG gõ tiếp câu 2 được!
    print("Bạn kia:", data.decode("utf-8"))
```
**Giải pháp 2 luồng cho mỗi bên:**
- **Luồng chính**: chỉ lo `while True: input()` → gửi tin đi.
- **Luồng phụ (`daemon=True`)**: chỉ lo `while True: recv()` → in `"Bạn kia: <nội dung>"`.

### Tình huống B — Server phục vụ nhiều Client (Đề 03 Câu 2)
Nếu chỉ có 1 luồng:
```python
while True:
    conn, addr = server.accept()  # Đón Client 1
    while True:
        data = conn.recv(4096)    # <-- Bị KẸT mãi ở Client 1!
        ...                       #     Client 2, 3 KHÔNG BAO GIỜ được accept()!
```
**Giải pháp mỗi Client một luồng riêng:**
- **Luồng chính (lễ tân)**: chỉ lo `while True: conn, addr = server.accept()`, đón xong giao ngay cho 1 nhân viên mới rồi quay lại cửa đón tiếp Client 2, 3, 4...
- **Mỗi luồng phụ (`daemon=True`)**: chăm sóc riêng 1 Client `(conn, addr)` từ lúc vào đến lúc thoát!

```mermaid
flowchart LR
    M["Luồng chính Server<br/>while True: accept()"] -->|"Giao Client 1"| T1["Luồng phụ 1<br/>recv() từ Client 1"]
    M -->|"Giao Client 2"| T2["Luồng phụ 2<br/>recv() từ Client 2"]
    M -->|"Giao Client 3"| T3["Luồng phụ 3<br/>recv() từ Client 3"]
```

---

## 6.3. Cú pháp `threading.Thread` và ý nghĩa từng tham số

```python
import threading

t = threading.Thread(
    target=ten_ham,       # Tên hàm luồng phụ sẽ chạy (KHÔNG CÓ dấu ()!)
    args=(conn, addr),    # Tuple các tham số truyền vào hàm đó
    daemon=True           # Luồng nền: tự tắt theo khi luồng chính kết thúc!
)
t.start()                 # Bắt đầu chạy luồng phụ (phải gọi .start() mới chạy!)
```

### Giải thích 4 điểm CỰC DỄ NHẦM:
1. **`target=ten_ham`** (KHÔNG có `()`): giống hệt `command=` trong Tkinter! Nếu bạn viết `target=xu_ly(conn, addr)`, hàm `xu_ly` sẽ chạy ngay trên **luồng chính** và làm treo chương trình.
2. **`args=(conn,)`** — **dấu phẩy bắt buộc** khi chỉ có 1 tham số!
   - `(conn)` trong Python chỉ là `conn` trong dấu ngoặc thường, KHÔNG phải tuple → lỗi `TypeError`.
   - `(conn,)` mới là tuple có 1 phần tử → ĐÚNG!
   - Với 2 tham số `(conn, addr)` thì đã có dấu phẩy rồi.
3. **`daemon=True`** (*luồng nền / luồng ma*):
   - Khi luồng chính kết thúc (ví dụ bạn gõ `q` thoát Chat hoặc nhấn `Ctrl+C` tắt Server), **tất cả luồng phụ `daemon=True` tự động kết thúc theo**, chương trình thoát sạch sẽ không bị treo cứng ở terminal!
   - Nếu để `daemon=False` (mặc định), khi bạn gõ `q` thoát, chương trình vẫn không chịu tắt nếu luồng phụ còn kẹt ở `recv()`!
4. **`t.start()` vs `t.join()`**:
   - `t.start()`: khởi động luồng phụ rồi **trả về ngay** để luồng chính làm việc khác.
   - `t.join()`: bắt luồng hiện tại **đứng chờ** cho đến khi luồng `t` chạy xong hẳn. (Trong Server multi-client và Chat có `daemon=True`, ta thường **không gọi `join()`** vì luồng chính còn phải chạy `accept()` hoặc `input()`!)

---

## 6.4. Ví dụ 1: Thread đơn giản (quan sát 2 việc chạy song song)

```python
import threading
import time

def cong_viec_phu(ten, so_lan):
    for i in range(1, so_lan + 1):
        print(f"  [Luồng phụ - {ten}] Bước {i}")
        time.sleep(0.5)

t = threading.Thread(target=cong_viec_phu, args=("Tải file", 4), daemon=True)
t.start()

# Luồng chính vẫn chạy song song ngay lập tức!
for j in range(1, 5):
    print(f"[Luồng chính] Xử lý việc {j}")
    time.sleep(0.3)

t.join()  # Đợi luồng phụ làm nốt trước khi kết thúc chương trình
print("Hoàn tất cả hai!")
```

---

## 6.5. Ví dụ 2: Server phục vụ nhiều Client đồng thời

Đây chính là mô hình cốt lõi của **Đề 03 Câu 2** (đổi sang cổng thử nghiệm `50001` để không đụng đề thi).

```python
import socket
import threading

HOST = "0.0.0.0"
PORT = 50001

def xu_ly_client(conn, addr):
    print(f"Đã kết nối với {addr}")
    try:
        while True:
            data = conn.recv(4096)
            if not data:  # Client đóng kết nối bình thường
                break
            print(f"{addr} : {data.decode('utf-8')}")
    except OSError:
        pass
    finally:
        print(f"{addr} đã thoát.")
        conn.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()
print(f"Server multi-client đang chờ tại cổng {PORT}...")

try:
    while True:
        conn, addr = server.accept()
        t = threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True)
        t.start()
except KeyboardInterrupt:
    print("\nĐã tắt server.")
finally:
    server.close()
```

**Điểm đáng chú ý:**
- Nếu 1 Client rút dây hoặc gõ `q`, chỉ **luồng phụ của riêng Client đó** rơi vào `finally` và gọi `conn.close()`. Luồng chính và tất cả các Client khác **vẫn chạy hoàn toàn bình thường**!

---

## 6.6. Ví dụ 3: Chat hai chiều (tư duy dùng cho Đề 01 Câu 2)

Một mẹo tinh tế trong bài Chat 2 chiều: **khi chính BẠN gõ `q` và đóng socket**, luồng phụ của bạn đang kẹt trong `sock.recv(4096)` sẽ lập tức bị ném `OSError`! Nếu không có biến cờ báo hiệu "chính mình tự thoát", luồng phụ sẽ in nhầm câu `"Bạn kia đã thoát. Gõ q để kết thúc."`!

Ta giải quyết gọn gàng bằng một đối tượng **`threading.Event()`** (một chiếc cờ an toàn giữa các luồng):
- Ban đầu cờ chưa bật (`tu_thoat.is_set()` là `False`).
- Khi bạn gõ `q`: bật cờ `tu_thoat.set()`, rồi mới `sock.close()`.
- Trong luồng nhận, khi gặp `b""` hoặc `OSError`: **kiểm tra `if not tu_thoat.is_set():`** thì mới in `"Bạn kia đã thoát. Gõ q để kết thúc."`!

```python
import socket
import threading

def chay_chat(conn):
    tu_thoat = threading.Event()  # Cờ báo hiệu chính mình chủ động gõ q

    def nhan_tin():
        while True:
            try:
                data = conn.recv(4096)
                if not data:
                    if not tu_thoat.is_set():
                        print("\nBạn kia đã thoát. Gõ q để kết thúc.")
                    break
                print(f"\nBạn kia: {data.decode('utf-8')}")
            except OSError:
                if not tu_thoat.is_set():
                    print("\nBạn kia đã thoát. Gõ q để kết thúc.")
                break

    t = threading.Thread(target=nhan_tin, daemon=True)
    t.start()

    # Luồng chính chỉ lo input() và gửi
    while True:
        try:
            msg = input()
        except EOFError:
            msg = "q"
        if msg == "q":
            tu_thoat.set()
            break
        if not msg.strip():
            continue
        try:
            conn.sendall(msg.encode("utf-8"))
        except OSError:
            print("Kết nối đã bị đóng. Đang thoát...")
            break

    conn.close()
```
*(Ở [07_SIX_EXERCISES_SOLUTIONS.md](./07_SIX_EXERCISES_SOLUTIONS.md), hàm này sẽ được tách rõ thành 2 file `hoi_thoai_server.py` và `hoi_thoai_client.py` hoàn chỉnh, chạy độc lập!)*

---

## 6.7. Lỗi thường gặp với Threading

| Lỗi | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Chương trình bị kẹt, không đón Client thứ 2 | Viết `target=xu_ly_client(conn, addr)` (có dấu `()`!) | Bỏ `()`, dùng `target=xu_ly_client, args=(conn, addr)` |
| `TypeError: ... argument after * must be an iterable` | Viết `args=(conn)` thiếu dấu phẩy | Viết `args=(conn,)` |
| Gọi `t = Thread(...)` mà luồng không chạy | Quên gọi `t.start()` | Luôn gọi `t.start()` |
| Gõ `q` thoát rồi nhưng terminal vẫn treo không về dấu nhắc | Quên `daemon=True` | Thêm `daemon=True` vào `Thread(...)` |
| Khi tự gõ `q` vẫn hiện `"Bạn kia đã thoát"` | Đóng socket khi luồng nhận chưa biết là mình tự thoát | Dùng cờ `tu_thoat = threading.Event()` |

---

## 6.8. Bài tập nhỏ tự luyện

1. Viết chương trình có 2 luồng phụ: luồng 1 đếm số từ `1` đến `5` (cách nhau 0,3 giây), luồng 2 in các chữ cái `A` đến `E` (cách nhau 0,5 giây). Dùng `join()` để đợi cả hai in xong rồi in `"Xong!"`.
2. Ở Ví dụ 2, mở 1 terminal chạy server và 2 terminal chạy client (có thể dùng `demo_client.py` hoặc viết client gửi tin 1 chiều). Cho Client 1 thoát, xác nhận Client 2 vẫn gửi được tin bình thường!

Tiếp theo: chinh phục dạng bài tinh tế nhất trong 3 đề — Truyền file qua TCP ở [06_FILE_TRANSFER.md](./06_FILE_TRANSFER.md)!

---

# Chương 7. Truyền file qua TCP

Truyền file qua TCP (Đề 02 Câu 2) là bài **dễ mất điểm oan nhất** nếu bạn chỉ học thuộc mà không hiểu bản chất luồng byte TCP. Hiểu xong chương này, bạn sẽ thấy mọi dòng code trong bài truyền file đều có lý do cực kỳ hợp lý!

---

## 7.1. Đọc và ghi file ở chế độ nhị phân (`"rb"` và `"wb"`)

Khi mở file bằng `open()`:
- Chế độ văn bản (`"r"`, `"w"`): Python cố gắng dịch byte thành chữ (UTF-8) và biến đổi ký tự xuống dòng `\r\n`. Nếu mở ảnh `.jpg`, file `.pdf`, `.zip`, `.mp4` bằng `"r"` → **văng lỗi hoặc hỏng sạch file!**
- Chế độ nhị phân (*binary*):
  - **`"rb"`** (*read binary*): đọc từng byte nguyên bản của **mọi loại file** (cả `.txt`, `.jpg`, `.mp4` đều chuẩn 100%).
  - **`"wb"`** (*write binary*): ghi nguyên bản từng byte xuống ổ cứng.

```python
# Đọc file theo từng khối 4096 byte (KHÔNG đọc cả file vào RAM bằng f.read()!)
with open("du_lieu.bin", "rb") as f:
    while True:
        chunk = f.read(4096)   # mỗi lần chỉ đọc tối đa 4096 byte (4 KB)
        if not chunk:          # b"" -> đã đọc đến cuối file (EOF)
            break
        # xử lý chunk (ví dụ sock.sendall(chunk))
```

**Vì sao đề cấm đọc cả file vào bộ nhớ một lần?**
Nếu file nặng `2 GB` mà bạn gọi `data = f.read()`, máy tính phải cấp phát `2 GB` RAM cùng lúc → rất dễ tràn RAM và không thể in tiến độ `%` sau từng khối được!

---

## 7.2. Thư viện `os` và `sys` dùng trong bài truyền file

| Lệnh | Công dụng | Ví dụ |
| --- | --- | --- |
| `sys.argv[1]` | Lấy đường dẫn file người dùng gõ trên dòng lệnh | `python client.py bai_tap/anh.jpg` → `"bai_tap/anh.jpg"` |
| `os.path.basename(path)` | Cắt bỏ mọi thư mục phía trước, **chỉ giữ lại tên file** | `os.path.basename("../../hack.py")` → `"hack.py"` |
| `os.path.getsize(path)` | Lấy kích thước thật của file (đơn vị byte, kiểu `int`) | `os.path.getsize("anh.jpg")` → `200000` |
| `os.path.isfile(path)` | Kiểm tra đường dẫn có tồn tại và là file thật không | `True` / `False` |
| `os.makedirs("bai_nop", exist_ok=True)` | Tự tạo thư mục `bai_nop/` nếu chưa có; nếu đã có rồi thì **không báo lỗi** | Tạo thư mục an toàn |
| `os.path.join("bai_nop", ten_file)` | Ghép thư mục + tên file đúng chuẩn cả Windows lẫn Linux | `"bai_nop/anh.jpg"` |

### Vì sao `os.path.basename()` giúp chống tấn công *path traversal* (`../`)?
Giả sử một Client xấu tính gửi tên file trong header là:
```text
../../../Windows/System32/file_nguy_hiem.dll
```
hoặc trên Linux:
```text
../../.bashrc
```
Nếu Server ngây thơ làm `os.path.join("bai_nop", ten_file)`, file sẽ bị ghi đè ra **ngoài thư mục `bai_nop/`**!
Khi đi qua `os.path.basename(ten_file)`, mọi tiền tố `../` hay thư mục cha đều bị gọt sạch, chỉ còn đúng `file_nguy_hiem.dll` → luôn nằm an toàn bên trong `bai_nop/`.

*(Lưu ý nhỏ: nếu tên file gửi từ Windows chứa dấu `\` mà Server chạy trên Linux, ta có thể làm thêm `.replace("\\", "/")` trước `os.path.basename()` để chặn triệt để cả hai hệ điều hành!)*

---

## 7.3. Giao thức *header độ dài đi trước*: `ten_file|kich_thuoc\n`

Vì TCP là **luồng byte liên tục** (đã học ở Chương 5), nếu Client cứ thế đẩy byte file ảnh sang, Server sẽ không biết:
1. Lưu file này với **tên** gì?
2. Khi nào thì **hết file** (nếu không muốn phải đóng kết nối để báo)?

Vì vậy Đề 02 quy ước một giao thức cực rõ ràng:

```text
[ten_file|kich_thuoc\n][byte thứ 1][byte thứ 2]...[byte thứ kich_thuoc]
|<----- HEADER ------->|<-------------- NỘI DUNG FILE ---------------->|
```

### Sơ đồ luồng truyền file giữa Client và Server

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server (cổng 65473)

    C->>S: connect((HOST, 65473))
    C->>S: sendall(b"anh.jpg|200000\n")
    Note over S: Đọc từng byte tới b"\n" -> tách ten_file, kich_thuoc
    S->>S: os.path.basename(), os.makedirs("bai_nop", exist_ok=True)
    loop Đọc file "rb" theo chunk 4096 byte
        C->>S: sendall(chunk)
        C->>C: In "Đã gửi X%"
        S->>S: recv(min(4096, con_lai)) -> ghi vào file "wb"
    end
    S->>C: sendall(b"OK\n")
    C->>C: Đọc phản hồi -> In "Server: OK"
    C->>S: close()
    Note over S: Quay lại accept() đón client tiếp theo!
```

---

## 7.4. Hai cạm bẫy CHẾT NGƯỜI và cách giải quyết chuẩn

### Cạm bẫy 1: Đọc header bằng `conn.recv(1024)` làm HỎNG file!
Hãy tưởng tượng Client gửi liền 2 lệnh:
```python
client.sendall(b"anh.jpg|200000\n")
client.sendall(chunk_1)   # 4096 byte đầu tiên của ảnh
```
Do TCP gom dữ liệu thành luồng byte, nếu Server viết:
```python
# ❌ SAI NGHIÊM TRỌNG!
header = conn.recv(1024)
```
Biến `header` có thể chứa: `b"anh.jpg|200000\n\xff\xd8\xff\xe0..."` — **nó đã nuốt mất hơn 1000 byte đầu của bức ảnh!** Sau đó vòng lặp nhận file sẽ bị thiếu 1000 byte đầu và treo chờ mãi mãi (hoặc lưu ra file ảnh bị hỏng!).

**✅ Cách đọc đúng 100%: đọc từng byte một cho đến gặp `b"\n"`:**
```python
def doc_mot_dong(conn):
    buf = bytearray()
    while True:
        byte = conn.recv(1)
        if not byte:           # Client ngắt kết nối trước khi gửi xong header
            return None
        if byte == b"\n":      # Đã hết dòng tiêu đề — KHÔNG nuốt lẹm 1 byte nào của file!
            break
        buf.extend(byte)
    return buf.decode("utf-8")
```
Chỉ tốn khoảng 10 dòng code, nhưng đảm bảo **tuyệt đối chính xác vị trí byte đầu tiên của file**! *(Ta cũng dùng lại đúng hàm `doc_mot_dong(client)` này ở phía Client để đọc dòng `"OK\n"` phản hồi từ Server!)*

### Cạm bẫy 2: Giả định một lần `recv(4096)` sẽ nhận đủ 4096 byte
Trên mạng thật (và cả loopback với file lớn), `conn.recv(4096)` **chỉ hứa trả về tối đa 4096 byte** — rất thường xuyên nó chỉ trả về `1460` hoặc `2920` byte!

Ngoài ra, nếu Client giữ kết nối mở để chờ `OK\n`, Server **KHÔNG** được chờ `recv()` trả về `b""` (vì Client chưa đóng kết nối!). Server phải **đếm chính xác `con_lai = kich_thuoc`**:

```python
con_lai = kich_thuoc
with open(duong_dan_luu, "wb") as f:
    while con_lai > 0:
        chunk = conn.recv(min(4096, con_lai))
        if not chunk:
            # Client ngắt kết nối khi CHƯA gửi đủ kich_thuoc byte!
            raise ConnectionError("Client ngắt kết nối giữa chừng")
        f.write(chunk)
        con_lai -= len(chunk)   # Trừ đúng len(chunk), KHÔNG trừ cứng 4096!
```
Chú ý `con_lai -= len(chunk)`: giả sử bạn yêu cầu `recv(4096)` mà hệ điều hành mới giao `1500` byte, ta ghi `1500` byte và trừ đúng `1500`! Nhờ vậy vòng lặp chỉ kết thúc khi **đủ từng byte một** của file.

Và `min(4096, con_lai)` đảm bảo: khi chỉ còn `300` byte cuối cùng, ta chỉ yêu cầu đọc đúng `300` byte (không bao giờ đọc lố sang dữ liệu khác nếu có).

---

## 7.5. Cách tính phần trăm tiến độ (và xử lý file rỗng 0 byte!)

Ở phía Client:
```python
da_gui = 0
if kich_thuoc == 0:
    print("Đã gửi 100%")
else:
    with open(duong_dan, "rb") as f:
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            client.sendall(chunk)
            da_gui += len(chunk)
            phan_tram = int(da_gui * 100 / kich_thuoc)
            print(f"Đã gửi {phan_tram}%")
```
- **Tại sao kiểm tra `if kich_thuoc == 0:`?** Vì nếu bạn gửi file rỗng `0` byte mà vẫn tính `da_gui * 100 / kich_thuoc`, chương trình sẽ văng lỗi `ZeroDivisionError`!
- **`int(da_gui * 100 / kich_thuoc)`**: cho ra số nguyên đẹp mắt `"Đã gửi 2%"`, `"Đã gửi 45%"`, ..., `"Đã gửi 100%"` — khớp đúng ảnh Terminal mẫu trong Đề 02!

---

## 7.6. Xử lý khi Client ngắt kết nối giữa chừng

Khi Client đang gửi dở file `video.mp4` mà bị tắt cửa sổ / rớt mạng:
1. Vòng lặp nhận của Server thấy `not chunk` (trong khi `con_lai > 0`) hoặc gặp `OSError`.
2. Server bắt ngoại lệ → in đúng thông báo đề yêu cầu:
   ```text
   Lỗi: client ngắt kết nối giữa chừng
   ```
3. Server **xóa file nhận dở** (nếu đã tạo trên đĩa, bằng `os.remove(duong_dan_luu)` để tránh để lại file rác bị hỏng trong `bai_nop/`!).
4. Server đóng `conn.close()` và **quay lại đầu vòng lặp `while True: server.accept()`** để phục vụ Client tiếp theo — **chương trình Server không được dừng!**

---

## 7.7. Bài tập nhỏ tự luyện

1. Giải thích bằng lời của bạn: tại sao lệnh `conn.recv(1024)` để đọc dòng tiêu đề `ten_file|kich_thuoc\n` lại có thể làm hỏng file ảnh?
2. Viết hàm `doc_mot_dong(conn)` và kiểm tra bằng `socket.socketpair()` (hoặc 2 terminal) xem nếu gửi liền `b"test.txt|5\nHELLO"`, gọi `doc_mot_dong` xong rồi gọi `recv(5)` có thu được đúng `b"HELLO"` không.
3. Trong vòng lặp nhận file `while con_lai > 0:`, chuyện gì sẽ xảy ra nếu ta viết nhầm `con_lai -= 4096` thay vì `con_lai -= len(chunk)`?

Bây giờ bạn đã đủ 100% vũ khí lý thuyết! Bước vào chương quan trọng nhất: **Giải chi tiết 6 dạng bài trong 3 đề** ở [07_SIX_EXERCISES_SOLUTIONS.md](./07_SIX_EXERCISES_SOLUTIONS.md)!

---

# Chương 8. Giải đầy đủ 6 dạng bài trong 3 đề ôn tập

Đây là chương quan trọng nhất của bộ tài liệu. Cả 6 bài đều giữ **nguyên văn** yêu cầu, công thức, cổng mạng, tên file, quy tắc kiểm tra dữ liệu và thông báo xuất ra từ 3 file PDF gốc.

> **Cách học chương này hiệu quả nhất:** Với mỗi bài, hãy đọc **Phần 1** và **Phần 2** rồi tự gấp tài liệu viết thử trước khi xem **Phần 3**. Nếu bí đoạn nào mới mở đúng đoạn đó ra xem — làm vậy bạn sẽ tự code được trong phòng thi!

---

## BÀI 1 — Đề 01, Câu 1 (5,0 điểm): Máy tính chỉ số BMI

**Tên file nộp bài:** `MSSV_Cau1.py`

### Phần 1: Phân tích đề
- **Yêu cầu tổng thể:** Ứng dụng Tkinter tính chỉ số `BMI = cân nặng / chiều cao²` (kg, m) và vẽ biểu đồ cột lịch sử các lần đã tính nhúng ngay trong cửa sổ.
- **Chia thành 4 chức năng đúng theo thang điểm đề:**
  1. **(1,25đ)** Giao diện: dùng `grid()` xếp 3 `Label` + 3 `Entry` (`Họ tên`, `Cân nặng (kg)`, `Chiều cao (m)`), 1 `Button("Tính BMI")` dùng `command`, 1 `Label` hiển thị kết quả. Bố cục 2 khung trái/phải giống Hình 1.
  2. **(1,00đ)** Validate: họ tên không rỗng; cân nặng là số từ `0` đến `300`; chiều cao là số từ `0.5` đến `2.5`; sai thì hiện `messagebox.showerror` và **không tính, không vẽ**.
  3. **(1,25đ)** Tính toán: `BMI = round(can_nang / (chieu_cao ** 2), 1)`. Xếp loại: `< 18.5` Gầy; `18.5` đến dưới `25` Bình thường; `25` đến dưới `30` Thừa cân; `>= 30` Béo phì. `Label` hiển thị dạng `"BMI = 22.5 (Bình thường)"`. Tính xong xóa trống 3 ô `Entry`.
  4. **(1,50đ)** Biểu đồ cột nhúng: mỗi lần tính thêm 1 cột, trục x là họ tên, chiều cao cột là BMI, ghi số BMI (1 chữ số thập phân) trên đầu cột, có tiêu đề `"Chỉ số BMI đã tính"` và nhãn trục y `"BMI"`.
- **Kiến thức sử dụng:** `Tk`, `LabelFrame`, `Label`, `Entry`, `Button`, `messagebox`, `grid()`/`pack()`, `try/except ValueError`, `if/elif/else`, `round()`, `f-string`, `list.append()`, `Figure`, `Axes`, `bar()`, `text()`, `FigureCanvasTkAgg`.
- **Thứ tự triển khai (25–30 phút):** Dựng khung trái/phải + form `grid()` → nhúng `FigureCanvasTkAgg` rỗng → viết hàm `xep_loai_bmi()` → viết hàm `ve_bieu_do()` → viết hàm `tinh_bmi()` (validate → tính → cập nhật Label → xóa Entry → thêm list → vẽ lại).

### Phần 2: Tư duy giải quyết
- **Lưu lịch sử bằng 2 list song song** đặt ngoài hàm callback: `ds_ten = []` và `ds_bmi = []`. Mỗi lần nhập hợp lệ sẽ `append` vào cả 2 list rồi gọi `ve_bieu_do()`.
- **Tránh đè cột khi 2 người trùng tên:** Thay vì `ax.bar(ds_ten, ds_bmi)` (sẽ đè cột nếu 2 người cùng tên `"An"`), ta vẽ theo vị trí số `x = list(range(len(ds_ten)))` rồi gắn nhãn bằng `ax.set_xticks(x)` và `ax.set_xticklabels(ds_ten)`.
- **Nhất quán giữa số hiển thị và xếp loại:** Tính `bmi = round(can_nang / (chieu_cao ** 2), 1)` rồi dùng chính `bmi` đã làm tròn đó để xét `if/elif`.
- **Luồng hoạt động:** Mở cửa sổ → người dùng điền 3 ô → bấm `"Tính BMI"` → kiểm tra 3 ô → sai thì báo lỗi & `return` → đúng thì tính BMI, hiện Label kết quả, xóa 3 ô, thêm vào `ds_ten`/`ds_bmi`, gọi `ax.clear()` → vẽ lại cột + số trên đỉnh → `canvas.draw()`.

### Phần 3: Code hoàn chỉnh (`MSSV_Cau1.py`) — `[TỐI THIỂU ĐI THI]`

```python
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Lưu lịch sử các lần đã tính (phải đặt NGOÀI hàm callback)
ds_ten = []
ds_bmi = []


def xep_loai_bmi(bmi):
    """Xếp loại BMI theo đúng các mốc của đề."""
    if bmi < 18.5:
        return "Gầy"
    elif bmi < 25:
        return "Bình thường"
    elif bmi < 30:
        return "Thừa cân"
    else:
        return "Béo phì"


def ve_bieu_do():
    """Xóa hình cũ và vẽ lại toàn bộ biểu đồ cột."""
    ax.clear()
    if not ds_bmi:
        ax.set_title("Chỉ số BMI đã tính")
        ax.set_ylabel("BMI")
        canvas.draw()
        return

    vi_tri_x = list(range(len(ds_ten)))
    mau_cot = [f"C{i % 10}" for i in range(len(ds_bmi))]
    ax.bar(vi_tri_x, ds_bmi, color=mau_cot)

    ax.set_xticks(vi_tri_x)
    ax.set_xticklabels(ds_ten)
    ax.set_title("Chỉ số BMI đã tính")
    ax.set_ylabel("BMI")

    # Mở rộng trần trục y thêm 15% để chữ số trên đỉnh cột không chạm viền
    gia_tri_max = max(ds_bmi)
    ax.set_ylim(0, gia_tri_max * 1.15 if gia_tri_max > 0 else 10)

    # Ghi số BMI (1 chữ số thập phân) ngay trên đầu mỗi cột
    for i, gia_tri in enumerate(ds_bmi):
        ax.text(i, gia_tri + (gia_tri_max * 0.02), f"{gia_tri:.1f}", ha="center", va="bottom")

    fig.tight_layout()
    canvas.draw()


def tinh_bmi():
    """Hàm callback khi người dùng nhấn nút 'Tính BMI'."""
    ho_ten = entry_ten.get().strip()
    can_nang_str = entry_can_nang.get().strip()
    chieu_cao_str = entry_chieu_cao.get().strip()

    # 1. Kiểm tra họ tên không để trống
    if not ho_ten:
        messagebox.showerror("Lỗi dữ liệu", "Họ tên không được để trống!")
        return

    # 2. Kiểm tra cân nặng và chiều cao có phải số thực hay không
    try:
        can_nang = float(can_nang_str)
        chieu_cao = float(chieu_cao_str)
    except ValueError:
        messagebox.showerror("Lỗi dữ liệu", "Cân nặng và chiều cao phải là số!")
        return

    # 3. Kiểm tra miền giá trị theo đúng yêu cầu đề bài
    # (Lưu ý mở rộng: thực tế cân nặng nên > 0, ở đây bám sát đề "từ 0 đến 300")
    if not (0 <= can_nang <= 300):
        messagebox.showerror("Lỗi dữ liệu", "Cân nặng phải từ 0 đến 300 (kg)!")
        return

    if not (0.5 <= chieu_cao <= 2.5):
        messagebox.showerror("Lỗi dữ liệu", "Chiều cao phải từ 0.5 đến 2.5 (m)!")
        return

    # 4. Tính BMI, làm tròn 1 chữ số thập phân và xếp loại
    bmi = round(can_nang / (chieu_cao ** 2), 1)
    xep_loai = xep_loai_bmi(bmi)

    # 5. Hiển thị kết quả đúng định dạng đề yêu cầu
    lbl_ket_qua.config(text=f"BMI = {bmi:.1f} ({xep_loai})")

    # 6. Xóa trống ba ô nhập để nhập người tiếp theo
    entry_ten.delete(0, tk.END)
    entry_can_nang.delete(0, tk.END)
    entry_chieu_cao.delete(0, tk.END)
    entry_ten.focus()  # Tùy chọn tiện lợi: đưa con trỏ về ô Họ tên

    # 7. Lưu lịch sử và cập nhật biểu đồ cột
    ds_ten.append(ho_ten)
    ds_bmi.append(bmi)
    ve_bieu_do()


# --- Dựng giao diện chính ---
root = tk.Tk()
root.title("Máy tính chỉ số BMI")

# Chia 2 khung trái/phải bằng pack()
khung_trai = tk.LabelFrame(root, text="Thông tin", padx=12, pady=12)
khung_trai.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

khung_phai = tk.LabelFrame(root, text="Biểu đồ", padx=8, pady=8)
khung_phai.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

# Bên trong khung_trai CHỈ dùng grid()
tk.Label(khung_trai, text="Họ tên").grid(row=0, column=0, sticky="w", pady=6)
entry_ten = tk.Entry(khung_trai, width=18)
entry_ten.grid(row=0, column=1, padx=8, pady=6)

tk.Label(khung_trai, text="Cân nặng (kg)").grid(row=1, column=0, sticky="w", pady=6)
entry_can_nang = tk.Entry(khung_trai, width=18)
entry_can_nang.grid(row=1, column=1, padx=8, pady=6)

tk.Label(khung_trai, text="Chiều cao (m)").grid(row=2, column=0, sticky="w", pady=6)
entry_chieu_cao = tk.Entry(khung_trai, width=18)
entry_chieu_cao.grid(row=2, column=1, padx=8, pady=6)

btn_tinh = tk.Button(khung_trai, text="Tính BMI", command=tinh_bmi, padx=10, pady=4)
btn_tinh.grid(row=3, column=0, columnspan=2, pady=12)

lbl_ket_qua = tk.Label(khung_trai, text="")
lbl_ket_qua.grid(row=4, column=0, columnspan=2, pady=6)

# Bên trong khung_phai CHỈ dùng pack() để nhúng biểu đồ Matplotlib
fig = Figure(figsize=(5.5, 4.2), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=khung_phai)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

ve_bieu_do()
root.mainloop()
```

### Phần 4: Giải thích code chi tiết
- **`ds_ten = []`, `ds_bmi = []` ở ngoài hàm:** Lưu dữ liệu tích lũy giữa các lần bấm nút. Nếu đưa vào trong `tinh_bmi()`, mỗi lần bấm sẽ xóa sạch người cũ, biểu đồ chỉ còn 1 cột.
- **`vi_tri_x = list(range(len(ds_ten)))` + `set_xticks` + `set_xticklabels`:** Tạo vị trí rời nhau `0, 1, 2...` cho mỗi lần tính rồi gắn nhãn tên lên trên. Nếu bỏ và truyền thẳng `ds_ten` vào `ax.bar()`, 2 người trùng tên sẽ đè thành 1 cột!
- **`gia_tri_max * 1.15` trong `ax.set_ylim(...)`:** Nâng đỉnh trục y cao hơn cột cao nhất 15%. Nếu bỏ, số `34.9` nằm trên đầu cột Dung sẽ bị sát/cắt mất ở cạnh trên khung biểu đồ. (Điều kiện `if gia_tri_max > 0 else 10` tránh lỗi khi nhập cân nặng đúng bằng `0`.)
- **`if not ho_ten: messagebox.showerror(...); return`:** Thoát sớm (*early return*). Nếu bỏ `return`, chương trình vẫn chạy tiếp xuống dưới và tính toán trên dữ liệu sai.
- **`entry_ten.delete(0, tk.END)`:** Xóa từ ký tự thứ `0` đến cuối ô. Nếu quên, người dùng phải tự bôi đen xóa tay mỗi lần nhập người mới.
- **`command=tinh_bmi`:** Không có dấu `()`. Nếu viết `command=tinh_bmi()`, hàm chạy ngay khi mở cửa sổ và báo lỗi "Họ tên không được để trống!", còn sau đó bấm nút không phản hồi.
- **Dòng chảy dữ liệu:** `Entry.get()` (`str`) → `strip()` → `float()` → công thức `bmi` (`float`) → `round(..., 1)` → `xep_loai_bmi()` (`str`) → cập nhật `Label` + `append` vào `ds_ten`, `ds_bmi` → `ve_bieu_do()` → `canvas.draw()`.

### Phần 5: Kiểm thử
- **Cách chạy:** `python3 MSSV_Cau1.py` (trên Windows dùng `python MSSV_Cau1.py`).
- **Input mẫu (khớp Hình 1 của Đề 01) và output mong đợi:**

| Lần | Họ tên | Cân nặng | Chiều cao | `Label` hiển thị | Cột trên biểu đồ |
| --- | --- | --- | --- | --- | --- |
| 1 | `An` | `65` | `1.70` | `BMI = 22.5 (Bình thường)` | `An` cao `22.5` (xanh dương) |
| 2 | `Bình` | `50` | `1.72` | `BMI = 16.9 (Gầy)` | `Bình` cao `16.9` (cam) |
| 3 | `Cường` | `80` | `1.68` | `BMI = 28.3 (Thừa cân)` | `Cường` cao `28.3` (xanh lá) |
| 4 | `Dung` | `95` | `1.65` | `BMI = 34.9 (Béo phì)` | `Dung` cao `34.9` (đỏ) |

  Sau mỗi lần bấm, cả 3 ô nhập đều phải **trống hoàn toàn**.
- **Test dữ liệu sai (đều phải bật `showerror` và không thêm cột):**
  - Họ tên `"   "`, cân nặng `60`, chiều cao `1.7` → báo lỗi họ tên.
  - Cân nặng `"abc"` hoặc `-1` hoặc `301` → báo lỗi cân nặng.
  - Chiều cao `0.4` hoặc `2.6` hoặc `"1,70"` → báo lỗi chiều cao.
- **Test trường hợp biên:** nhập 2 người trùng tên `"An"` → phải hiện **2 cột `"An"` đứng cạnh nhau**, không bị đè!
- **Checklist tự chấm:** `[ ]` Dùng `grid()` xếp 3 cặp Label/Entry `[ ]` Nút `"Tính BMI"` dùng `command` `[ ]` Validate đủ 3 điều kiện bằng `showerror` `[ ]` Đúng 4 mốc xếp loại `[ ]` Xóa trống 3 ô sau tính `[ ]` Ghi số 1 chữ số thập phân trên đầu cột, tiêu đề `"Chỉ số BMI đã tính"`, nhãn y `"BMI"`.

---

## BÀI 2 — Đề 01, Câu 2 (5,0 điểm): Chat 1-1 nói tự do bằng TCP (cổng `65471`)

**Tên file nộp bài:** `MSSV_hoi_thoai_server.py` và `MSSV_hoi_thoai_client.py` *(theo lưu ý đầu đề 01: đặt đúng tên `hoi_thoai_server.py`, `hoi_thoai_client.py` và thêm `MSSV_` phía trước).*

### Phần 1: Phân tích đề
- **Yêu cầu tổng thể:** Chương trình chat 1-1 hai chiều qua TCP cổng `65471`. Hai bên gõ bất cứ lúc nào, không cần chờ nhau trả lời.
- **Chia thành 4 chức năng đúng theo thang điểm đề:**
  1. **(1,0đ)** Server tạo TCP `SOCK_STREAM`, `bind(("0.0.0.0", 65471))`, `listen()`, `accept()` 1 client. Client `connect()` tới IP lấy từ `sys.argv[1]`, không nhập mặc định `"127.0.0.1"`.
  2. **(2,0đ)** Mỗi bên có 1 luồng phụ `threading.Thread(..., daemon=True)` chỉ lo nhận và in `"Bạn kia: <nội dung>"`; luồng chính chỉ lo `input()` và gửi, gõ được nhiều câu liên tiếp.
  3. **(1,0đ)** Không gửi câu rỗng; `encode()`/`decode()` theo `utf-8`, hiển thị đúng tiếng Việt có dấu.
  4. **(1,0đ)** Gõ `q` để thoát. Bên còn lại in `"Bạn kia đã thoát. Gõ q để kết thúc."` khi `recv()` trả về `b""` hoặc gặp `OSError`, không in lỗi.
- **Kiến thức sử dụng:** `socket` (`AF_INET`, `SOCK_STREAM`, `SO_REUSEADDR`, `bind`, `listen`, `accept`, `connect`, `sendall`, `recv`, `close`), `threading.Thread(daemon=True)`, `threading.Event`, `sys.argv`, `utf-8`, `try/except OSError`.
- **Thứ tự triển khai:** Viết khung Server kết nối 1 Client trước → viết hàm `nhan_tin()` chạy trên luồng phụ (có cờ `tu_thoat`) → viết vòng lặp `input()` + gửi ở luồng chính → viết Client tương tự (chỉ khác đoạn kết nối).

### Phần 2: Tư duy giải quyết
- Vì cả `input()` lẫn `recv()` đều là **hàm chặn** (*blocking*), mỗi bên **bắt buộc dùng 2 luồng**: luồng phụ chỉ `recv()` + in; luồng chính chỉ `input()` + `sendall()`.
- **Tránh lỗi in giả khi chính mình thoát:** Khi bạn gõ `q` và gọi `conn.close()`, luồng phụ đang kẹt ở `conn.recv(4096)` sẽ lập tức nhận `OSError`. Dùng cờ `tu_thoat = threading.Event()` để phân biệt: nếu `tu_thoat.is_set()` là `True` (chính mình vừa gõ `q`) thì im lặng kết thúc luồng phụ; nếu `False` (bên kia thoát thật hoặc đứt mạng) thì in `"Bạn kia đã thoát. Gõ q để kết thúc."`.
- Dùng `sendall()` + `encode("utf-8")` và `decode("utf-8", errors="replace")` giúp không bao giờ bị văng lỗi nếu mạng bị cắt đúng giữa một ký tự tiếng Việt nhiều byte.

### Phần 3: Code hoàn chỉnh — `[TỐI THIỂU ĐI THI]`

**File 1: `MSSV_hoi_thoai_server.py`** (chạy TRƯỚC)
```python
import socket
import threading

HOST = "0.0.0.0"
PORT = 65471


def chay_tro_chuyen(conn):
    """Dùng 1 luồng phụ nhận tin, luồng chính nhập và gửi tin."""
    tu_thoat = threading.Event()

    def nhan_tin():
        while True:
            try:
                data = conn.recv(4096)
                if not data:  # Bên kia đóng kết nối bình thường
                    if not tu_thoat.is_set():
                        print("Bạn kia đã thoát. Gõ q để kết thúc.")
                    break
                tin_nhan = data.decode("utf-8", errors="replace")
                print(f"Bạn kia: {tin_nhan}")
            except OSError:   # Kết nối bị cắt đột ngột
                if not tu_thoat.is_set():
                    print("Bạn kia đã thoát. Gõ q để kết thúc.")
                break

    luong_nhan = threading.Thread(target=nhan_tin, daemon=True)
    luong_nhan.start()

    print("Đã kết nối! Gõ tin để gửi bất cứ lúc nào, gõ q để thoát.")
    try:
        while True:
            try:
                msg = input()
            except EOFError:
                msg = "q"

            if msg == "q":
                tu_thoat.set()
                break
            if not msg.strip():
                continue  # Không gửi câu rỗng

            try:
                conn.sendall(msg.encode("utf-8"))
            except OSError:
                print("Bạn kia đã thoát. Gõ q để kết thúc.")
                break
    finally:
        tu_thoat.set()
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Server đang chờ kết nối tại cổng {PORT}...")

    try:
        conn, addr = server.accept()
        print(f"Đã kết nối với {addr}")
        chay_tro_chuyen(conn)
    except KeyboardInterrupt:
        print("\nĐã dừng server.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
```

**File 2: `MSSV_hoi_thoai_client.py`** (chạy SAU)
```python
import socket
import sys
import threading

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = 65471


def chay_tro_chuyen(sock):
    """Dùng 1 luồng phụ nhận tin, luồng chính nhập và gửi tin."""
    tu_thoat = threading.Event()

    def nhan_tin():
        while True:
            try:
                data = sock.recv(4096)
                if not data:
                    if not tu_thoat.is_set():
                        print("Bạn kia đã thoát. Gõ q để kết thúc.")
                    break
                tin_nhan = data.decode("utf-8", errors="replace")
                print(f"Bạn kia: {tin_nhan}")
            except OSError:
                if not tu_thoat.is_set():
                    print("Bạn kia đã thoát. Gõ q để kết thúc.")
                break

    luong_nhan = threading.Thread(target=nhan_tin, daemon=True)
    luong_nhan.start()

    print("Đã kết nối! Gõ tin để gửi bất cứ lúc nào, gõ q để thoát.")
    try:
        while True:
            try:
                msg = input()
            except EOFError:
                msg = "q"

            if msg == "q":
                tu_thoat.set()
                break
            if not msg.strip():
                continue  # Không gửi câu rỗng

            try:
                sock.sendall(msg.encode("utf-8"))
            except OSError:
                print("Bạn kia đã thoát. Gõ q để kết thúc.")
                break
    finally:
        tu_thoat.set()
        sock.close()


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
    except OSError:
        print(f"Không kết nối được tới server {HOST}:{PORT}")
        client.close()
        return

    chay_tro_chuyen(client)


if __name__ == "__main__":
    main()
```

### Phần 4: Giải thích code chi tiết
- **`server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)`:** Cho phép khởi động lại Server ngay sau khi thoát mà không bị lỗi `Address already in use`.
- **`server.bind(("0.0.0.0", 65471))`:** Mở cổng `65471` trên tất cả card mạng của máy. Nếu đổi thành `"127.0.0.1"`, máy khác trong LAN sẽ không kết nối được.
- **`HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"`:** Lấy IP từ dòng lệnh nếu có truyền; nếu chỉ chạy `python MSSV_hoi_thoai_client.py` thì tự dùng `127.0.0.1`. Nếu viết thẳng `sys.argv[1]` không kiểm tra `len()`, sẽ văng `IndexError`.
- **`threading.Thread(target=nhan_tin, daemon=True)`:** Chạy hàm `nhan_tin` song song với vòng lặp `input()`. Bỏ `daemon=True` thì khi bạn thoát luồng chính, tiến trình có thể bị treo nếu luồng nhận chưa dừng.
- **`if not tu_thoat.is_set():`:** Ngăn luồng phụ in nhầm `"Bạn kia đã thoát..."` khi **chính bạn** là người gõ `q`.
- **`if not msg.strip(): continue`:** Bỏ qua khi người dùng nhấn Enter rỗng hoặc chỉ gõ dấu cách.
- **`if not data:` (khi `recv` trả `b""`) và `except OSError:`:** Bắt cả 2 kiểu ngắt kết nối (đóng lịch sự và tắt đột ngột bằng `Ctrl+C`/đóng terminal), đều in đúng `"Bạn kia đã thoát. Gõ q để kết thúc."` mà không in traceback lỗi.

### Phần 5: Kiểm thử
- **Cách chạy (2 terminal):**
  - Terminal 1 (Server — chạy trước): `python3 MSSV_hoi_thoai_server.py`
  - Terminal 2 (Client — chạy sau): `python3 MSSV_hoi_thoai_client.py` *(hoặc `python3 MSSV_hoi_thoai_client.py 127.0.0.1`)*
- **Kịch bản test & output mong đợi:**
  1. Từ Client gõ liên tiếp 3 câu **không chờ Server trả lời**:
     - `Xin chào`
     - `Mình đang test tiếng Việt: ă â đ ê ô ơ ư`
     - *(bấm Enter rỗng / gõ 3 dấu cách)* → không gửi đi, bên Server không in `"Bạn kia: "`.
     - Server phải hiện đúng cả 2 câu tiếng Việt có dấu, không lỗi font.
  2. Từ Server gõ lại `Chào bạn, nghe rõ!` → Client hiện `Bạn kia: Chào bạn, nghe rõ!`.
  3. Từ Client gõ `q` → Client thoát sạch không lỗi; bên Server hiện `Bạn kia đã thoát. Gõ q để kết thúc.`. Sau đó Server gõ `q` → thoát sạch.
  4. **Test lỗi kết nối:** Chạy Client khi Server chưa bật → in `Không kết nối được tới server 127.0.0.1:65471`, không văng traceback.
  5. **Test ngắt đột ngột:** Khi đang chat, nhấn tắt ngang cửa sổ Client (hoặc `Ctrl+C`) → Server in `Bạn kia đã thoát. Gõ q để kết thúc.`, không văng lỗi đỏ.
- **Checklist tự chấm:** `[ ]` Cổng `65471`, `0.0.0.0`, `sys.argv[1]` mặc định `127.0.0.1` `[ ]` Mỗi bên có `Thread(..., daemon=True)` `[ ]` In đúng `"Bạn kia: <nội dung>"` `[ ]` Chặn tin rỗng, đúng UTF-8 `[ ]` Gõ `q` thoát, bên kia in đúng `"Bạn kia đã thoát. Gõ q để kết thúc."` kể cả khi cắt đột ngột.

---

## BÀI 3 — Đề 02, Câu 1 (5,0 điểm): Thống kê điểm thi theo xếp loại

**Tên file nộp bài:** `MSV_ho_ten_cau1.py`

### Phần 1: Phân tích đề
- **Yêu cầu tổng thể:** Ứng dụng Tkinter nhập dãy điểm cách nhau bởi dấu phẩy, **không dùng `Button`**, mọi chức năng đặt trong thanh **`Menu`** dùng `command`, vẽ biểu đồ tròn tỉ lệ xếp loại nhúng trong cửa sổ.
- **Chia thành 4 chức năng đúng theo thang điểm đề:**
  1. **(0,75đ)** Một `Label("Dãy điểm:")` và một `Entry` để nhập dãy điểm cách nhau bởi dấu phẩy. **KHÔNG dùng `Button`.**
  2. **(1,00đ)** Kiểm tra dãy không rỗng và mọi phần tử là số từ `0` đến `10`; sai thì `messagebox.showerror`.
  3. **(2,00đ)** Đếm theo đúng các mốc: **Giỏi** (`>= 8`), **Khá** (`6.5` đến dưới `8`), **Trung bình** (`5` đến dưới `6.5`), **Yếu** (`< 5`). Vẽ biểu đồ tròn nhúng trong cửa sổ, có tên xếp loại (nhãn hoặc chú thích) và phần trăm (`autopct`), **bỏ xếp loại không có ai**, tiêu đề ghi tổng số sinh viên.
  4. **(1,25đ)** Thanh Menu gồm 2 menu:
     - `"Tệp"`: `"Thống kê"`, `"Lưu ảnh"` (lưu ra `thongke.png`), `"Thoát"`.
     - `"Trợ giúp"`: `"Cách xếp loại"` (hiện `messagebox.showinfo` ghi các mốc xếp loại).
- **Kiến thức sử dụng:** `Tk`, `Menu`, `add_command`, `add_cascade`, `LabelFrame`, `Label`, `Entry`, `messagebox.showerror`/`showinfo`, `split()`, `strip()`, `try/except ValueError`, `if/elif/else`, `Figure`, `Axes`, `pie()`, `autopct`, `axis("equal")`, `fig.savefig()`, `FigureCanvasTkAgg`.
- **Thứ tự triển khai:** Dựng thanh `Menu` (2 menu, 4 mục) → dựng `LabelFrame` trên cùng chứa `Label` + `Entry` → nhúng khung biểu đồ bên dưới → viết hàm `thong_ke()` → viết `luu_anh()` → viết `hien_cach_xep_loai()`.

### Phần 2: Tư duy giải quyết
- **Kiểm tra dữ liệu chặt chẽ:** Ngoài kiểm tra ô rỗng và không phải số, phải chặn các ca bẫy như `"8, , 9"` hoặc `"8, 9,"` (bằng `if not muc:` sau `strip()`).
- **Lọc bỏ xếp loại bằng 0:** Tạo 3 list song song (`nhan`, `so_luong`, `mau`). Dùng vòng lặp chỉ giữ lại các phần tử có `sl > 0`.
- **Màu sắc giống Hình 1 Đề 02:** Giỏi (`tab:green`), Khá (`tab:blue`), Trung bình (`tab:orange`), Yếu (`tab:red`), `startangle=90`, `autopct="%1.0f%%"`, tiêu đề `f"Tỉ lệ xếp loại ({tong} sinh viên)"`.
- **Cờ trạng thái `da_ve_bieu_do`:** Giúp menu `"Tệp → Lưu ảnh"` nhắc người dùng bấm `"Thống kê"` trước nếu chưa có biểu đồ, tránh lưu ra ảnh trắng tinh!

### Phần 3: Code hoàn chỉnh (`MSV_ho_ten_cau1.py`) — `[TỐI THIỂU ĐI THI]`

```python
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Cờ đánh dấu đã có biểu đồ hay chưa (để cảnh báo khi bấm Lưu ảnh quá sớm)
da_ve_bieu_do = False


def doc_va_kiem_tra_diem():
    """Đọc chuỗi từ Entry và trả về danh sách điểm hợp lệ, hoặc None nếu lỗi."""
    chuoi = entry_diem.get().strip()
    if not chuoi:
        messagebox.showerror("Lỗi dữ liệu", "Dãy điểm không được để trống!")
        return None

    ds_diem = []
    for phan in chuoi.split(","):
        phan = phan.strip()
        if not phan:
            messagebox.showerror("Lỗi dữ liệu", "Có phần tử rỗng giữa các dấu phẩy!")
            return None
        try:
            diem = float(phan)
        except ValueError:
            messagebox.showerror("Lỗi dữ liệu", f"'{phan}' không phải là số hợp lệ!")
            return None
        if not (0 <= diem <= 10):
            messagebox.showerror("Lỗi dữ liệu", f"Điểm {diem} phải nằm từ 0 đến 10!")
            return None
        ds_diem.append(diem)

    return ds_diem


def thong_ke():
    """Callback cho menu Tệp -> Thống kê."""
    global da_ve_bieu_do

    ds_diem = doc_va_kiem_tra_diem()
    if ds_diem is None:
        return

    # Đếm đúng tại các mốc 8, 6.5, 5
    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0
    for d in ds_diem:
        if d >= 8:
            gioi += 1
        elif d >= 6.5:
            kha += 1
        elif d >= 5:
            trung_binh += 1
        else:
            yeu += 1

    # Bỏ xếp loại không có sinh viên nào (sl == 0)
    nhan_goc = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    so_luong_goc = [gioi, kha, trung_binh, yeu]
    mau_goc = ["tab:green", "tab:blue", "tab:orange", "tab:red"]

    nhan_ve = []
    so_luong_ve = []
    mau_ve = []
    for nhan, sl, mau in zip(nhan_goc, so_luong_goc, mau_goc):
        if sl > 0:
            nhan_ve.append(nhan)
            so_luong_ve.append(sl)
            mau_ve.append(mau)

    tong = len(ds_diem)

    # Xóa biểu đồ cũ và vẽ biểu đồ tròn mới
    ax.clear()
    ax.pie(
        so_luong_ve,
        labels=nhan_ve,
        colors=mau_ve,
        autopct="%1.0f%%",
        startangle=90,
    )
    ax.axis("equal")
    ax.set_title(f"Tỉ lệ xếp loại ({tong} sinh viên)")
    fig.tight_layout()
    canvas.draw()

    da_ve_bieu_do = True


def luu_anh():
    """Callback cho menu Tệp -> Lưu ảnh."""
    if not da_ve_bieu_do:
        messagebox.showerror("Chưa có biểu đồ", "Hãy chọn 'Tệp → Thống kê' trước khi lưu ảnh!")
        return

    try:
        fig.savefig("thongke.png", dpi=100, bbox_inches="tight")
        messagebox.showinfo("Thành công", "Đã lưu biểu đồ ra file thongke.png")
    except OSError as loi:
        messagebox.showerror("Lỗi lưu file", f"Không thể lưu ảnh: {loi}")


def hien_cach_xep_loai():
    """Callback cho menu Trợ giúp -> Cách xếp loại."""
    noi_dung = (
        "Quy định xếp loại điểm thi:\n"
        "- Giỏi: từ 8 đến 10\n"
        "- Khá: từ 6.5 đến dưới 8\n"
        "- Trung bình: từ 5 đến dưới 6.5\n"
        "- Yếu: dưới 5"
    )
    messagebox.showinfo("Cách xếp loại", noi_dung)


# --- Dựng giao diện chính (KHÔNG DÙNG Button) ---
root = tk.Tk()
root.title("Thống kê điểm thi")

# Thanh Menu
menubar = tk.Menu(root)

menu_tep = tk.Menu(menubar, tearoff=0)
menu_tep.add_command(label="Thống kê", command=thong_ke)
menu_tep.add_command(label="Lưu ảnh", command=luu_anh)
menu_tep.add_separator()
menu_tep.add_command(label="Thoát", command=root.destroy)
menubar.add_cascade(label="Tệp", menu=menu_tep)

menu_tro_giup = tk.Menu(menubar, tearoff=0)
menu_tro_giup.add_command(label="Cách xếp loại", command=hien_cach_xep_loai)
menubar.add_cascade(label="Trợ giúp", menu=menu_tro_giup)

root.config(menu=menubar)

# Khung nhập dãy điểm ở phía trên
khung_nhap = tk.LabelFrame(root, text="Điểm thi (cách nhau bởi dấu phẩy)", padx=10, pady=8)
khung_nhap.pack(fill=tk.X, padx=10, pady=8)

tk.Label(khung_nhap, text="Dãy điểm:").pack(side=tk.LEFT, padx=(0, 8))
entry_diem = tk.Entry(khung_nhap, width=55)
entry_diem.pack(side=tk.LEFT, fill=tk.X, expand=True)

# Khung biểu đồ ở phía dưới
khung_bieu_do = tk.Frame(root, padx=8, pady=4)
khung_bieu_do.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

fig = Figure(figsize=(5.6, 4.0), dpi=100)
ax = fig.add_subplot(111)
ax.axis("off")  # Ẩn trục x/y lúc mới mở chưa thống kê
canvas = FigureCanvasTkAgg(fig, master=khung_bieu_do)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

root.mainloop()
```

### Phần 4: Giải thích code chi tiết
- **Tuyệt đối không có `tk.Button`:** Bám đúng yêu cầu đề *"không dùng Button: các chức năng đặt trong menu"*.
- **`tearoff=0`:** Xóa đường gạch ngang rời ở đầu menu thả xuống của Tkinter (trên Windows/Linux nhìn chuyên nghiệp hơn).
- **`global da_ve_bieu_do`:** Vì trong `thong_ke()` ta **gán lại** `da_ve_bieu_do = True`, bắt buộc phải có `global` để Python sửa biến ngoài hàm chứ không tạo biến cục bộ mới.
- **Thứ tự `if d >= 8 / elif d >= 6.5 / elif d >= 5 / else`:** Ranh giới `8` vào Giỏi, `6.5` vào Khá, `5` vào Trung bình, `4.99` vào Yếu. Nếu đảo ngược (`>= 5` trước `>= 8`), mọi điểm `>= 5` đều rơi vào Trung bình!
- **`autopct="%1.0f%%"`:** Hiển thị số nguyên phần trăm (`30%`, `20%`) đúng Hình 1. Hai dấu `%%` để in ra ký tự `%`.
- **`fig.savefig("thongke.png", ...)`:** Lưu đúng tờ giấy `fig` của Matplotlib. Không dùng `plt.savefig()` (sẽ ra ảnh trắng!).
- **`ax.axis("off")` ban đầu:** Lúc mới mở chưa bấm `Thống kê`, tránh hiện hệ trục tọa độ `0.0..1.0` trống rỗng xấu xí. Khi `ax.clear()` + `ax.pie()` chạy sau đó, `ax.pie()` tự đặt lại hiển thị phù hợp.

### Phần 5: Kiểm thử
- **Cách chạy:** `python3 MSV_ho_ten_cau1.py`
- **Input mẫu (khớp Hình 1 Đề 02):** `8.5, 7, 9, 4.5, 6, 7.5, 5.5, 8, 3, 6.5`
- **Thao tác & output mong đợi:**
  1. Chọn `Tệp → Thống kê`:
     - Tiêu đề: `Tỉ lệ xếp loại (10 sinh viên)`.
     - Giỏi (8.5, 9, 8): `3` → `30%` (xanh lá).
     - Khá (7, 7.5, 6.5): `3` → `30%` (xanh dương).
     - Trung bình (6, 5.5): `2` → `20%` (cam).
     - Yếu (4.5, 3): `2` → `20%` (đỏ).
  2. Chọn `Tệp → Lưu ảnh`: sinh ra file `thongke.png` trong cùng thư mục, mở lên giống hệt biểu đồ trên cửa sổ.
  3. Chọn `Trợ giúp → Cách xếp loại`: bật `showinfo` ghi rõ 4 mốc.
  4. Chọn `Tệp → Thoát`: đóng cửa sổ gọn gàng.
- **Test dữ liệu sai:**
  - `""` hoặc `"   "` → báo lỗi rỗng.
  - `"8, , 9"` hoặc `"8, 9,"` → báo lỗi phần tử rỗng.
  - `"8, gio, 9"` → báo lỗi không phải số.
  - `"-1, 8"` hoặc `"8, 10.5"` → báo lỗi ngoài khoảng 0–10.
- **Test bỏ xếp loại 0:** nhập `8, 8.5, 9, 5, 6` → chỉ hiện `Giỏi` (`60%`) và `Trung bình` (`40%`), **không hiện** `Khá` và `Yếu`!
- **Checklist tự chấm:** `[ ]` Không dùng `Button` `[ ]` Có đủ 2 menu `"Tệp"` và `"Trợ giúp"` đúng các mục `[ ]` Validate `[0, 10]` + rỗng `[ ]` Đúng mốc 8, 6.5, 5 `[ ]` Bỏ mục 0, có nhãn + `%`, tiêu đề có tổng SV `[ ]` Lưu ra `thongke.png`.

---

## BÀI 4 — Đề 02, Câu 2 (5,0 điểm): Gửi file bằng TCP (cổng `65473`)

**Tên file nộp bài:** `msv_ho_ten_client.py` và `msv_ho_ten_server.py`

### Phần 1: Phân tích đề
- **Yêu cầu tổng thể:** Truyền file qua TCP cổng `65473` theo quy ước độ dài đi trước: client gửi dòng tiêu đề `ten_file|kich_thuoc\n`, sau đó gửi nội dung nhị phân.
- **Chia thành 4 chức năng đúng theo thang điểm đề:**
  1. **(1,25đ)** Client nhận đường dẫn file từ `sys.argv[1]`, gửi tiêu đề rồi gửi nội dung theo từng khối `4096` byte; mở file chế độ `"rb"`, **không đọc cả file vào bộ nhớ một lần**.
  2. **(1,25đ)** Client in tiến độ theo phần trăm (`"Đã gửi 45%"`) sau mỗi khối, rồi chờ server xác nhận và in `"Server: OK"`.
  3. **(1,25đ)** Server đọc dòng tiêu đề, nhận đúng `kich_thuoc` byte (mỗi lần `recv(min(4096, con_lai))`), ghi vào thư mục `bai_nop/` (tự tạo nếu chưa có) ở chế độ `"wb"`, rồi gửi `OK\n`; xong một client thì chờ client tiếp theo.
  4. **(1,25đ)** Server lấy tên file bằng `os.path.basename()` để chặn đường dẫn kiểu `../`. Nếu client ngắt giữa chừng, server in `"Lỗi: client ngắt kết nối giữa chừng"` và tiếp tục chờ client khác, **chương trình không bị dừng**.
- **Kiến thức sử dụng:** `socket`, `os` (`path.basename`, `path.getsize`, `path.isfile`, `path.join`, `makedirs`, `remove`), `sys.argv`, `"rb"`/`"wb"`, chunk `4096`, `doc_mot_dong()` đọc từng byte tới `b"\n"`, `recv(min(4096, con_lai))`, tính `%`.
- **Thứ tự triển khai:** Viết hàm `doc_mot_dong(conn)` → viết Server (lặp `accept()`, đọc header, `basename()`, `makedirs`, vòng lặp nhận `con_lai`, gửi `OK\n`, bắt ngắt kết nối) → viết Client (đọc `sys.argv[1]`, gửi header, đọc/gửi từng chunk 4096 + in `%`, đọc phản hồi `OK\n`).

### Phần 2: Tư duy giải quyết
- **Bắt buộc đọc header từng byte đến `b"\n"`:** Tuyệt đối không dùng `conn.recv(1024)` vì TCP là luồng byte có thể gộp header và đầu file lại với nhau.
- **Đếm chính xác `con_lai = kich_thuoc`:** Mỗi lần gọi `chunk = conn.recv(min(4096, con_lai))`, kiểm tra `not chunk` (nếu client rớt mạng giữa chừng), ghi `chunk` vào file `"wb"`, rồi trừ `con_lai -= len(chunk)`.
- **Bảo mật đường dẫn:** Làm `ten_file_sach = os.path.basename(ten_file.replace("\\", "/"))` để chặn cả `../` (Linux) lẫn `..\` (Windows). Nếu tên sau khi làm sạch rỗng hoặc là `"."`/`".."`, từ chối ngay.
- **Tránh chia cho 0 & rác ổ cứng:** Client xử lý riêng `kich_thuoc == 0` (in `"Đã gửi 100%"`); Server nếu nhận lỗi giữa chừng thì xóa file đang ghi dở để `bai_nop/` không chứa file hỏng.
- **Tham số IP linh hoạt (tiện lợi mở rộng):** Đề chạy cục bộ với `python client.py anh.jpg` (mặc định `127.0.0.1`). Code cho phép tùy chọn truyền thêm IP qua `sys.argv[2]` nếu test 2 máy khác nhau.

### Phần 3: Code hoàn chỉnh — `[TỐI THIỂU ĐI THI]`

**File 1: `msv_ho_ten_server.py`** (chạy TRƯỚC)
```python
import os
import socket

HOST = "0.0.0.0"
PORT = 65473
BUFFER_SIZE = 4096
THU_MUC_LUU = "bai_nop"


def doc_mot_dong(conn):
    """Đọc từng byte cho tới b'\\n' để không đọc lẹm vào nội dung file."""
    du_lieu = bytearray()
    while True:
        byte = conn.recv(1)
        if not byte:
            return None
        if byte == b"\n":
            break
        du_lieu.extend(byte)
    return du_lieu.decode("utf-8", errors="replace")


def xu_ly_mot_client(conn, addr):
    print(f"Client mới: {addr}")
    duong_dan_luu = None
    nhan_thanh_cong = False

    try:
        # 1. Đọc dòng tiêu đề: ten_file|kich_thuoc\n
        dong_tieu_de = doc_mot_dong(conn)
        if not dong_tieu_de:
            print("Lỗi: client ngắt kết nối giữa chừng")
            return

        if "|" not in dong_tieu_de:
            print("Lỗi: tiêu đề không hợp lệ")
            return

        ten_file_tho, kich_thuoc_str = dong_tieu_de.rsplit("|", 1)
        kich_thuoc = int(kich_thuoc_str.strip())
        if kich_thuoc < 0:
            print("Lỗi: kích thước file không hợp lệ")
            return

        # 2. Chặn đường dẫn kiểu ../ hoặc ..\ bằng os.path.basename()
        ten_file = os.path.basename(ten_file_tho.replace("\\", "/")).strip()
        if not ten_file or ten_file in (".", ".."):
            print("Lỗi: tên file không hợp lệ")
            return

        # 3. Tự tạo thư mục bai_nop/ nếu chưa có
        os.makedirs(THU_MUC_LUU, exist_ok=True)
        duong_dan_luu = os.path.join(THU_MUC_LUU, ten_file)
        print(f"Đang nhận {ten_file} ({kich_thuoc} byte)")

        # 4. Nhận đúng kich_thuoc byte theo từng khối tối đa 4096 byte
        con_lai = kich_thuoc
        with open(duong_dan_luu, "wb") as f:
            while con_lai > 0:
                chunk = conn.recv(min(BUFFER_SIZE, con_lai))
                if not chunk:
                    raise ConnectionError("Client ngắt kết nối giữa chừng")
                f.write(chunk)
                con_lai -= len(chunk)

        nhan_thanh_cong = True
        print(f"Đã lưu {THU_MUC_LUU}/{ten_file}")

        # 5. Gửi xác nhận OK\n về cho client
        conn.sendall(b"OK\n")

    except (ConnectionError, OSError):
        print("Lỗi: client ngắt kết nối giữa chừng")
    except ValueError:
        print("Lỗi: kích thước file trong tiêu đề không phải số nguyên")
    finally:
        # Xóa file dở dang nếu client ngắt giữa chừng
        if not nhan_thanh_cong and duong_dan_luu and os.path.exists(duong_dan_luu):
            try:
                os.remove(duong_dan_luu)
            except OSError:
                pass
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"Server nhận file đang chờ tại cổng {PORT} ...")

    try:
        while True:
            conn, addr = server.accept()
            xu_ly_mot_client(conn, addr)
    except KeyboardInterrupt:
        print("\nĐã dừng server.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
```

**File 2: `msv_ho_ten_client.py`** (chạy SAU)
```python
import os
import socket
import sys

PORT = 65473
BUFFER_SIZE = 4096


def doc_mot_dong(sock):
    """Đọc phản hồi kết thúc bằng b'\\n' từ server."""
    du_lieu = bytearray()
    while True:
        byte = sock.recv(1)
        if not byte:
            return None
        if byte == b"\n":
            break
        du_lieu.extend(byte)
    return du_lieu.decode("utf-8", errors="replace")


def main():
    if len(sys.argv) < 2:
        print("Cách dùng: python msv_ho_ten_client.py <duong_dan_file> [IP_server]")
        return

    duong_dan_file = sys.argv[1]
    host = sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1"

    if not os.path.isfile(duong_dan_file):
        print(f"Lỗi: không tìm thấy file '{duong_dan_file}'")
        return

    ten_file = os.path.basename(duong_dan_file)
    kich_thuoc = os.path.getsize(duong_dan_file)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((host, PORT))
    except OSError:
        print(f"Không kết nối được tới server {host}:{PORT}")
        client.close()
        return

    try:
        # 1. Gửi dòng tiêu đề: ten_file|kich_thuoc\n
        tieu_de = f"{ten_file}|{kich_thuoc}\n".encode("utf-8")
        client.sendall(tieu_de)

        # 2. Mở file nhị phân "rb" và gửi từng khối 4096 byte
        if kich_thuoc == 0:
            print("Đã gửi 100%")
        else:
            da_gui = 0
            with open(duong_dan_file, "rb") as f:
                while True:
                    chunk = f.read(BUFFER_SIZE)
                    if not chunk:
                        break
                    client.sendall(chunk)
                    da_gui += len(chunk)
                    phan_tram = int(da_gui * 100 / kich_thuoc)
                    print(f"Đã gửi {phan_tram}%")

        # 3. Chờ server xác nhận OK\n
        phan_hoi = doc_mot_dong(client)
        if phan_hoi is None:
            print("Lỗi: server đã ngắt kết nối trước khi xác nhận")
        else:
            print(f"Server: {phan_hoi}")
    except OSError:
        print("Lỗi: mất kết nối với server trong khi gửi file")
    finally:
        client.close()


if __name__ == "__main__":
    main()
```

### Phần 4: Giải thích code chi tiết
- **`doc_mot_dong(conn)`:** Đọc đúng 1 byte mỗi lần cho đến `b"\n"`. Nếu đổi sang `conn.recv(1024)`, byte đầu file ảnh sẽ bị trộn vào header và làm hỏng file!
- **`rsplit("|", 1)`:** Tách ở dấu `|` **cuối cùng** thành đúng 2 phần `[tên_file, kích_thước]`. An toàn ngay cả khi lỡ có dấu `|` trong tên file.
- **`os.path.basename(ten_file_tho.replace("\\", "/"))`:** Gọt sạch mọi đường dẫn thư mục phía trước (như `../../`, `/etc/`, `C:\...`), ngăn ghi đè file ra ngoài `bai_nop/`.
- **`os.makedirs("bai_nop", exist_ok=True)`:** Tự tạo thư mục nếu chưa có; nếu đã có rồi thì bỏ qua, không ném `FileExistsError`.
- **`min(BUFFER_SIZE, con_lai)`:** Đảm bảo không đọc lố byte ở khối cuối cùng.
- **`con_lai -= len(chunk)`:** Trừ số byte **thực tế nhận được** (có thể nhỏ hơn 4096). Nếu trừ cứng `4096`, vòng lặp kết thúc sớm và file bị thiếu dữ liệu!
- **`with open(..., "rb")` / `"wb"`:** Giữ nguyên byte nhị phân và tự động đóng file ngay cả khi có lỗi.
- **`if not nhan_thanh_cong ... os.remove(duong_dan_luu)`:** Dọn sạch file rác bị tải dở khi client ngắt kết nối giữa chừng.
- **Vòng lặp `while True: conn, addr = server.accept()` ở `main()`:** Đảm bảo xong 1 client (thành công hoặc lỗi) đều quay lại chờ client tiếp theo.

### Phần 5: Kiểm thử
- **Cách chạy (2 terminal):**
  - Terminal 1 (Server): `python3 msv_ho_ten_server.py`
  - Terminal 2 (Client): `python3 msv_ho_ten_client.py anh.jpg` *(có thể tạo file test nhanh bằng lệnh `python3 -c "open('anh.jpg','wb').write(b'A'*200000)"`)*
- **Output mong đợi (khớp Terminal mẫu Đề 02):**
  - Server:
    ```text
    Server nhận file đang chờ tại cổng 65473 ...
    Client mới: ('127.0.0.1', 50630)
    Đang nhận anh.jpg (200000 byte)
    Đã lưu bai_nop/anh.jpg
    ```
  - Client:
    ```text
    Đã gửi 2%
    Đã gửi 4%
    ...
    Đã gửi 98%
    Đã gửi 100%
    Server: OK
    ```
- **So sánh nguyên vẹn file:** kiểm tra kích thước & nội dung `anh.jpg` và `bai_nop/anh.jpg` phải giống hệt nhau từng byte!
- **Test file rỗng (0 byte):** tạo file rỗng → Client in `Đã gửi 100%` và `Server: OK`, Server tạo file 0 byte trong `bai_nop/`.
- **Test path traversal (`../`):** gửi giả header `../../nguy_hiem.txt|5\nHELLO` → Server phải lưu tại `bai_nop/nguy_hiem.txt` chứ **KHÔNG** ghi ra thư mục cha!
- **Test ngắt kết nối giữa chừng:** gửi header `video.mp4|5242880\n` + 1000 byte rồi đóng socket ngay → Server in `Lỗi: client ngắt kết nối giữa chừng`, xóa file dở dang, và vẫn **nhận bình thường** file của Client tiếp theo!
- **Checklist tự chấm:** `[ ]` Cổng `65473` `[ ]` Client đọc `sys.argv[1]`, mở `"rb"`, chunk `4096`, không đọc cả file `[ ]` In tiến độ `%` và `Server: OK` `[ ]` Server đọc header chuẩn, nhận bằng `recv(min(4096, con_lai))`, lưu `bai_nop/` `"wb"`, gửi `OK\n` `[ ]` Dùng `os.path.basename()` `[ ]` Xử lý client ngắt giữa chừng và vẫn chạy tiếp.

---

## BÀI 5 — Đề 03, Câu 1 (5,0 điểm): Chuyển đổi nhiệt độ trong tuần

**Tên file nộp bài:** `MSV_ho_ten_cau1.py`

### Phần 1: Phân tích đề
- **Yêu cầu tổng thể:** Ứng dụng Tkinter chuyển đổi nhiệt độ 7 ngày (`T2 → CN`) giữa `°C` và `°F`, hiển thị thống kê (trung bình, cao nhất, thấp nhất) và vẽ biểu đồ đường nhúng trong cửa sổ.
- **Công thức:** `°F = °C × 9/5 + 32`; `°C = (°F − 32) × 5/9`.
- **Chia thành 4 chức năng đúng theo thang điểm đề:**
  1. **(1,25đ)** Một `Label` và một `Entry` nhập 7 nhiệt độ cách nhau bởi dấu phẩy; hai `Radiobutton` (`"°C → °F"`, `"°F → °C"`) dùng chung một `StringVar` (**mặc định `°C → °F`**); `Button("Chuyển đổi")` dùng `command`; một `Label` hiển thị kết quả.
  2. **(1,00đ)** Kiểm tra mọi giá trị là số và có **đúng 7 giá trị**; sai thì `messagebox.showerror` và không tính.
  3. **(1,25đ)** Đổi từng giá trị theo `Radiobutton` đang chọn, làm tròn 1 chữ số thập phân. `Label` hiển thị trung bình, cao nhất, thấp nhất kèm đơn vị — với dữ liệu mẫu là `"Trung bình: 86.0 °F; cao nhất: 91.4 °F; thấp nhất: 80.6 °F"`.
  4. **(1,50đ)** Vẽ biểu đồ đường (1 đường) nhúng trong cửa sổ: trục x là `T2` đến `CN`, trục y là nhiệt độ sau khi đổi, có **marker tròn** tại mỗi điểm, có tiêu đề, nhãn trục y ghi đơn vị (`°C` hoặc `°F`); bấm `"Chuyển đổi"` lại thì xóa hình cũ và vẽ lại.
- **Kiến thức sử dụng:** `Tk`, `LabelFrame`, `Label`, `Entry`, `Radiobutton`, `StringVar`, `Button`, `messagebox`, `split()`, `strip()`, `try/except ValueError`, `len()`, `sum()`, `max()`, `min()`, `round()`, `Figure`, `Axes`, `plot(..., marker="o")`, `ax.clear()`, `canvas.draw()`.
- **Thứ tự triển khai:** Dựng `LabelFrame("Dữ liệu")` dùng `grid()` cho ô nhập + 2 `Radiobutton` + nút `"Chuyển đổi"` + `Label` kết quả → nhúng `FigureCanvasTkAgg` ở dưới → viết hàm validate đúng 7 số → viết callback `chuyen_doi()`.

### Phần 2: Tư duy giải quyết
- Dùng `chieu_doi = tk.StringVar(value="C_to_F")` để mặc định luôn chọn `"°C → °F"` ngay khi mở ứng dụng.
- Chấp nhận cả **số âm** (vì nhiệt độ `°C` hay `°F` hoàn toàn có thể âm, ví dụ `-10`).
- **Tách riêng 2 thông tin khi vẽ:** nhãn trục x cố định `NGAY = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]`, danh sách `gia_tri_sau` gồm 7 số đã làm tròn 1 chữ số.
- Dùng `ax.clear()` trước mỗi lần vẽ để khi bấm chuyển từ `°C → °F` sang `°F → °C`, đường cũ biến mất hoàn toàn.

### Phần 3: Code hoàn chỉnh (`MSV_ho_ten_cau1.py`) — `[TỐI THIỂU ĐI THI]`

```python
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

NGAY_TRONG_TUAN = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]


def doc_7_nhiet_do():
    """Đọc và kiểm tra đầu vào phải là đúng 7 số thực (cho phép số âm)."""
    chuoi = entry_nhiet.get().strip()
    if not chuoi:
        messagebox.showerror("Lỗi dữ liệu", "Vui lòng nhập nhiệt độ 7 ngày!")
        return None

    cac_phan = chuoi.split(",")
    if len(cac_phan) != 7:
        messagebox.showerror(
            "Lỗi dữ liệu",
            f"Cần nhập đúng 7 giá trị cách nhau bởi dấu phẩy (hiện có {len(cac_phan)})!",
        )
        return None

    ds_nhiet = []
    for phan in cac_phan:
        phan = phan.strip()
        if not phan:
            messagebox.showerror("Lỗi dữ liệu", "Có giá trị rỗng giữa các dấu phẩy!")
            return None
        try:
            ds_nhiet.append(float(phan))
        except ValueError:
            messagebox.showerror("Lỗi dữ liệu", f"'{phan}' không phải là số hợp lệ!")
            return None

    return ds_nhiet


def chuyen_doi():
    """Callback khi người dùng nhấn nút 'Chuyển đổi'."""
    ds_goc = doc_7_nhiet_do()
    if ds_goc is None:
        return

    # Chuyển đổi theo Radiobutton đang chọn
    if chieu_doi.get() == "C_to_F":
        ds_ket_qua = [round(c * 9 / 5 + 32, 1) for c in ds_goc]
        don_vi = "°F"
        tieu_de = "Nhiệt độ trong tuần (đổi C sang F)"
    else:
        ds_ket_qua = [round((f - 32) * 5 / 9, 1) for f in ds_goc]
        don_vi = "°C"
        tieu_de = "Nhiệt độ trong tuần (đổi F sang C)"

    # Tính thống kê (làm tròn 1 chữ số thập phân)
    trung_binh = round(sum(ds_ket_qua) / len(ds_ket_qua), 1)
    cao_nhat = round(max(ds_ket_qua), 1)
    thap_nhat = round(min(ds_ket_qua), 1)

    lbl_ket_qua.config(
        text=(
            f"Trung bình: {trung_binh:.1f} {don_vi}; "
            f"cao nhất: {cao_nhat:.1f} {don_vi}; "
            f"thấp nhất: {thap_nhat:.1f} {don_vi}"
        )
    )

    # Xóa hình cũ và vẽ biểu đồ đường mới
    ax.clear()
    ax.plot(NGAY_TRONG_TUAN, ds_ket_qua, marker="o", color="C0")
    ax.set_title(tieu_de)
    ax.set_ylabel(f"Nhiệt độ ({don_vi})")
    fig.tight_layout()
    canvas.draw()


# --- Dựng giao diện chính ---
root = tk.Tk()
root.title("Chuyển đổi nhiệt độ")

khung_du_lieu = tk.LabelFrame(root, text="Dữ liệu", padx=12, pady=10)
khung_du_lieu.pack(fill=tk.X, padx=10, pady=8)

# Bên trong khung_du_lieu CHỈ dùng grid()
tk.Label(khung_du_lieu, text="Nhiệt độ 7 ngày (T2 → CN):").grid(row=0, column=0, sticky="w", pady=4)
entry_nhiet = tk.Entry(khung_du_lieu, width=38)
entry_nhiet.grid(row=0, column=1, padx=8, pady=4, sticky="ew")

tk.Label(khung_du_lieu, text="Chiều đổi:").grid(row=1, column=0, sticky="w", pady=4)
chieu_doi = tk.StringVar(value="C_to_F")  # Mặc định °C → °F

khung_radio = tk.Frame(khung_du_lieu)
khung_radio.grid(row=1, column=1, sticky="w", padx=8, pady=4)
tk.Radiobutton(khung_radio, text="°C → °F", variable=chieu_doi, value="C_to_F").pack(side=tk.LEFT, padx=(0, 12))
tk.Radiobutton(khung_radio, text="°F → °C", variable=chieu_doi, value="F_to_C").pack(side=tk.LEFT)

btn_doi = tk.Button(khung_du_lieu, text="Chuyển đổi", command=chuyen_doi, padx=10, pady=3)
btn_doi.grid(row=2, column=0, columnspan=2, pady=8)

lbl_ket_qua = tk.Label(khung_du_lieu, text="")
lbl_ket_qua.grid(row=3, column=0, columnspan=2, pady=2)

# Cho cột Entry giãn ra khi kéo rộng cửa sổ
khung_du_lieu.columnconfigure(1, weight=1)

# Khung biểu đồ đường phía dưới
khung_bieu_do = tk.Frame(root, padx=8, pady=4)
khung_bieu_do.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

fig = Figure(figsize=(5.8, 3.8), dpi=100)
ax = fig.add_subplot(111)
ax.set_title("Nhiệt độ trong tuần")
ax.set_ylabel("Nhiệt độ")
canvas = FigureCanvasTkAgg(fig, master=khung_bieu_do)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

root.mainloop()
```

### Phần 4: Giải thích code chi tiết
- **`tk.StringVar(value="C_to_F")`:** Hai `Radiobutton` trỏ cùng `variable=chieu_doi` nên tự loại trừ nhau; `value="C_to_F"` đặt mặc định `°C → °F` ngay lúc mở app.
- **`khung_radio = tk.Frame(khung_du_lieu)`:** Đặt 2 nút tròn cạnh nhau trên 1 hàng bằng `pack(side=tk.LEFT)` bên trong khung con, trong khi khung cha vẫn dùng `grid()` — tuân thủ tuyệt đối luật không trộn `pack`/`grid` cùng 1 cha!
- **`if len(cac_phan) != 7:`:** Chặn cả nhập thiếu (6 số) lẫn nhập thừa (8 số) hay thừa dấu phẩy cuối (`28, 30, 31, 33, 32, 29, 27,`).
- **`marker="o"`:** Tạo chấm tròn tại đúng 7 ngày `T2..CN` theo yêu cầu đề.
- **`ax.clear()` và `canvas.draw()`:** Xóa biểu đồ cũ mỗi khi bấm `"Chuyển đổi"` lại, tránh vẽ 2 đường chồng lên nhau.
- **Khớp từng ký tự kết quả mẫu:** Với `28, 30, 31, 33, 32, 29, 27`, đổi `°C → °F` được `[82.4, 86.0, 87.8, 91.4, 89.6, 84.2, 80.6]`, trung bình `86.0`, cao nhất `91.4`, thấp nhất `80.6` → in ra chính xác `"Trung bình: 86.0 °F; cao nhất: 91.4 °F; thấp nhất: 80.6 °F"`!

### Phần 5: Kiểm thử
- **Cách chạy:** `python3 MSV_ho_ten_cau1.py`
- **Input mẫu (khớp Hình 1 Đề 03):**
  - Nhập: `28, 30, 31, 33, 32, 29, 27`
  - Giữ mặc định `°C → °F`, bấm `"Chuyển đổi"`:
    - `Label`: `Trung bình: 86.0 °F; cao nhất: 91.4 °F; thấp nhất: 80.6 °F`
    - Biểu đồ: tiêu đề `Nhiệt độ trong tuần (đổi C sang F)`, trục y `Nhiệt độ (°F)`, 7 chấm tròn từ `T2` đến `CN`.
  - Đổi sang `°F → °C`, nhập `82.4, 86.0, 87.8, 91.4, 89.6, 84.2, 80.6`, bấm `"Chuyển đổi"`:
    - Đường cũ **biến mất**, hiện đường mới quanh mức 27–33°C, `Label`: `Trung bình: 30.0 °C; cao nhất: 33.0 °C; thấp nhất: 27.0 °C`, trục y `Nhiệt độ (°C)`.
- **Test dữ liệu sai:**
  - `""` → báo lỗi rỗng.
  - `28, 30, 31, 33, 32, 29` (6 số) → báo lỗi cần đúng 7 giá trị.
  - `28, 30, 31, 33, 32, 29, 27, 26` (8 số) → báo lỗi.
  - `28, abc, 31, 33, 32, 29, 27` → báo lỗi không phải số.
- **Test số âm:** `-5, -2, 0, 2, 5, 1, -1` (°C → °F) → chạy tốt, ra kết quả đúng!
- **Checklist tự chấm:** `[ ]` 2 `Radiobutton` chung 1 `StringVar`, mặc định `°C → °F` `[ ]` Validate đúng 7 số `[ ]` Đúng công thức, làm tròn 1 chữ số, hiện đủ TB/cao/thấp kèm đơn vị `[ ]` Biểu đồ đường có `marker="o"`, tiêu đề, nhãn y ghi đơn vị, xóa hình cũ vẽ lại.

---

## BÀI 6 — Đề 03, Câu 2 (5,0 điểm): Server nhận tin từ nhiều client bằng TCP (cổng `65475`)

**Tên file nộp bài:** `msv_ho_ten_server.py` và `msv_ho_ten_client.py`

### Phần 1: Phân tích đề
- **Yêu cầu tổng thể:** Nhiều client mở trên nhiều cửa sổ terminal gửi tin lên 1 server TCP cổng `65475`; server chỉ nhận và in ra màn hình, **không gửi tin lại cho client**.
- **Chia thành 4 chức năng đúng theo thang điểm đề:**
  - **Phía server (`msv_ho_ten_server.py`):**
    1. **(1,25đ)** Tạo TCP `SOCK_STREAM`, `bind(("0.0.0.0", 65475))`, `listen()`, lặp `accept()` trong `while True`; mỗi client mới vào in `"Đã kết nối với (ip, port)"`.
    2. **(1,25đ)** Mỗi client giao cho 1 luồng riêng `threading.Thread(target=..., args=(conn, addr), daemon=True)`; luồng đó lặp `recv()` và in `"(ip, port) : <nội dung>"`. Client thoát (`b""` hoặc `OSError`) thì in `"(ip, port) đã thoát."` và đóng socket client đó; các client khác vẫn gửi bình thường.
  - **Phía client (`msv_ho_ten_client.py`):**
    3. **(1,25đ)** Tạo TCP socket, `connect((HOST, 65475))`, `HOST` lấy từ `sys.argv[1]` (mặc định `"127.0.0.1"`). Kết nối được in `"Đã kết nối. Gõ tin để gửi, gõ q để thoát"`. Server chưa chạy thì in `"Không kết nối được tới server"` rồi kết thúc (bắt `ConnectionRefusedError`), không hiện lỗi.
    4. **(1,25đ)** Lặp nhập tin bằng `input()`: câu rỗng bỏ qua; gõ `q` đóng socket và kết thúc; câu khác `encode("utf-8")` rồi `sendall()`. Client chỉ gửi, không nhận. Server tắt giữa chừng thì in `"Mất kết nối với server"` và kết thúc.
- **Kiến thức sử dụng:** `socket`, `threading.Thread(target, args=(conn, addr), daemon=True)`, `sys.argv`, `utf-8`, `ConnectionRefusedError`, `OSError`.
- **Thứ tự triển khai:** Viết `xu_ly_client(conn, addr)` → viết vòng lặp `while True: accept()` trong Server → viết Client bắt `ConnectionRefusedError` → viết vòng lặp `input()` gửi tin bắt `OSError`.

### Phần 2: Tư duy giải quyết
- **Mô hình lễ tân + nhân viên riêng (Server):** Luồng chính chỉ làm nhiệm vụ `accept()` rồi lập tức đẻ ra 1 `Thread(..., daemon=True)` chăm sóc riêng `(conn, addr)`. Nhờ vậy dù 10 client gửi tin cùng lúc, không ai chặn ai!
- **Client đơn luồng siêu gọn:** Vì đề quy định *"Client chỉ gửi, không nhận tin"*, phía Client **không cần Threading**, chỉ lặp `input()` → `sendall()`.
- **Phát hiện server tắt giữa chừng khi đang gửi:** Trên TCP, khi server tắt đột ngột và client gọi `sendall()`, hệ điều hành sẽ ném `BrokenPipeError` hoặc `ConnectionResetError` — cả hai đều là lớp con của `OSError`, nên bắt `except OSError:` ở bước `sendall()` là bắt được trọn vẹn!

### Phần 3: Code hoàn chỉnh — `[TỐI THIỂU ĐI THI]`

**File 1: `msv_ho_ten_server.py`** (chạy TRƯỚC)
```python
import socket
import threading

HOST = "0.0.0.0"
PORT = 65475


def xu_ly_client(conn, addr):
    """Chạy trong một luồng riêng cho từng client."""
    try:
        while True:
            data = conn.recv(4096)
            if not data:  # Client đóng kết nối bình thường (gõ q)
                break
            tin_nhan = data.decode("utf-8", errors="replace")
            print(f"{addr} : {tin_nhan}")
    except OSError:       # Client bị ngắt đột ngột
        pass
    finally:
        print(f"{addr} đã thoát.")
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Server đang chờ nhiều client tại cổng {PORT}...")

    try:
        while True:
            conn, addr = server.accept()
            print(f"Đã kết nối với {addr}")
            t = threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        print("\nĐã dừng server.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
```

**File 2: `msv_ho_ten_client.py`** (chạy SAU ở nhiều cửa sổ terminal)
```python
import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = 65475


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
    except ConnectionRefusedError:
        print("Không kết nối được tới server")
        client.close()
        return
    except OSError:
        print("Không kết nối được tới server")
        client.close()
        return

    print("Đã kết nối. Gõ tin để gửi, gõ q để thoát")

    try:
        while True:
            try:
                msg = input()
            except EOFError:
                break

            if msg == "q":
                break
            if not msg.strip():
                continue  # Câu rỗng bỏ qua, không gửi

            try:
                client.sendall(msg.encode("utf-8"))
            except OSError:
                print("Mất kết nối với server")
                break
    finally:
        client.close()


if __name__ == "__main__":
    main()
```

### Phần 4: Giải thích code chi tiết
- **`server.listen()` (không truyền số):** Python tự dùng giá trị backlog hợp lý của hệ điều hành, nhận nhiều kết nối đồng thời thoải mái.
- **`threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True)`:** Truyền tên hàm (không `()`), tuple `(conn, addr)` cho đúng chữ ký hàm `xu_ly_client(conn, addr)`, và `daemon=True` để khi nhấn `Ctrl+C` tắt Server thì toàn bộ luồng phụ tắt theo ngay.
- **`finally: print(f"{addr} đã thoát."); conn.close()`:** Đảm bảo dù Client thoát bằng `q` hay tắt đột ngột đều in đúng thông báo thoát và đóng `conn` của riêng Client đó (không ảnh hưởng `server` hay các Client khác).
- **`except ConnectionRefusedError:`:** Bắt chính xác lỗi khi Server chưa chạy theo đúng yêu cầu đề 03, in `"Không kết nối được tới server"` rồi `return` gọn.
- **`except OSError:` ở `sendall()`:** Khi Server tắt giữa chừng, lần gửi tiếp theo của Client sẽ in `"Mất kết nối với server"` và thoát gọn. *(Lưu ý hệ điều hành: trên TCP, ngay khi Server vừa tắt, đôi khi lần `sendall()` đầu tiên ghi vào bộ đệm còn kịp, đến lần `sendall()` thứ 2 mới ném `ConnectionResetError`/`BrokenPipeError` — đây là hành vi chuẩn của TCP khi Client không mở luồng `recv()`.)*

### Phần 5: Kiểm thử
- **Cách chạy (3 terminal):**
  - Terminal 1 (Server): `python3 msv_ho_ten_server.py`
  - Terminal 2 (Client A): `python3 msv_ho_ten_client.py`
  - Terminal 3 (Client B): `python3 msv_ho_ten_client.py`
- **Output mong đợi:**
  - Server in:
    ```text
    Server đang chờ nhiều client tại cổng 65475...
    Đã kết nối với ('127.0.0.1', 51200)
    Đã kết nối với ('127.0.0.1', 51202)
    ('127.0.0.1', 51200) : Chào từ A (tiếng Việt có dấu: ă â đ)
    ('127.0.0.1', 51202) : Chào từ B
    ('127.0.0.1', 51200) đã thoát.
    ('127.0.0.1', 51202) : A thoát rồi nhưng B vẫn gửi tốt!
    ```
- **Test dữ liệu rỗng:** Ở Client bấm Enter rỗng / gõ dấu cách → Server **không** in dòng trắng.
- **Test Server chưa chạy:** Tắt Server rồi chạy Client → in `Không kết nối được tới server` và kết thúc gọn.
- **Test Server tắt giữa chừng:** Đang kết nối, nhấn `Ctrl+C` tắt Server, sau đó gõ gửi tin từ Client → in `Mất kết nối với server` và kết thúc gọn.
- **Checklist tự chấm:** `[ ]` Cổng `65475`, `0.0.0.0`, lặp `accept()` `[ ]` Mỗi client 1 `Thread(target=..., args=(conn, addr), daemon=True)` `[ ]` In đúng 3 mẫu câu server `[ ]` Client bắt `ConnectionRefusedError` `[ ]` Bỏ qua tin rỗng, gõ `q` thoát, UTF-8 `[ ]` Bắt `OSError` khi server tắt giữa chừng.

---

> Chúc mừng bạn đã đi hết cả 6 bài giải! Bước cuối cùng: **hệ thống hóa để nhận diện mọi đề biến thể** và **tự kiểm tra bằng đề thi thử 75 phút** ở [08_EXAM_PRACTICE.md](./08_EXAM_PRACTICE.md)!

---

# Chương 9. So sánh và nhận diện dạng bài

Khi bước vào phòng thi, đề mới sẽ **đổi chủ đề** (ví dụ không hỏi BMI nữa mà hỏi *Tính tiền điện*, không hỏi nhiệt độ nữa mà hỏi *Đổi tiền tệ* hoặc *Chi tiêu 7 ngày*). Nếu bạn hiểu cấu trúc chung, bạn chỉ mất **30 giây** để nhận diện đúng khung code cần gõ!

---

## 9.1. Bảng so sánh toàn diện 6 dạng bài

### Nhóm 1 — Câu 1 (GUI Tkinter + Matplotlib, 5,0 điểm)

| Tiêu chí | Đ1-C1: BMI | Đ2-C1: Thống kê điểm | Đ3-C1: Nhiệt độ 7 ngày |
| --- | --- | --- | --- |
| Dữ liệu nhập | **3 ô `Entry` riêng** (tên, số, số) | **1 ô `Entry`** dãy số phân tách `,` | **1 ô `Entry`** đúng **7 số** phân tách `,` |
| Cách kích hoạt | `Button("Tính BMI")` | **`Menu`** (**KHÔNG dùng `Button`!**) | `Button("Chuyển đổi")` + `Radiobutton`/`StringVar` |
| Điều kiện validate | Tên ≠ rỗng; cn ∈ `[0, 300]`; cc ∈ `[0.5, 2.5]` | Không rỗng; mọi số ∈ `[0, 10]` | Không rỗng; mọi phần tử là số; **đúng 7 số** |
| Xử lý chính | `round(cn/cc², 1)` + 4 mốc xếp loại + xóa 3 ô | Đếm 4 mốc (8, 6.5, 5) + **lọc bỏ mục 0** | Đổi C↔F + `sum/len`, `max`, `min` |
| Loại biểu đồ | **Cột (`ax.bar`)** — tích lũy qua list | **Tròn (`ax.pie`)** — vẽ lại mới | **Đường (`ax.plot`)** — vẽ lại mới |
| Chi tiết ăn điểm biểu đồ | Ghi số `:.1f` trên đầu cột, `set_ylim`, màu khác nhau | `labels`, `autopct="%1.0f%%"`, bỏ 0, tiêu đề tổng SV | `marker="o"`, tiêu đề + nhãn y ghi đơn vị |
| Tính năng phụ | `entry.delete(0, tk.END)` | `fig.savefig("thongke.png")` + `Trợ giúp → Cách xếp loại` | 2 `Radiobutton` chung `StringVar`, mặc định `°C → °F` |

### Nhóm 2 — Câu 2 (Mạng TCP Socket, 5,0 điểm)

| Tiêu chí | Đ1-C2: Chat 1-1 | Đ2-C2: Gửi file | Đ3-C2: Multi-client |
| --- | --- | --- | --- |
| Cổng TCP | `65471` | `65473` | `65475` |
| Địa chỉ Server bind | `"0.0.0.0"` | `"0.0.0.0"` | `"0.0.0.0"` |
| `sys.argv[1]` ở Client | IP server (mặc định `127.0.0.1`) | **Đường dẫn file** (IP mặc định `127.0.0.1`) | IP server (mặc định `127.0.0.1`) |
| Số client Server phục vụ | **1** client | **Nhiều** (lần lượt từng cái) | **Nhiều** (đồng thời bằng Thread) |
| Chiều dữ liệu | **2 chiều** tự do | Client → File nhị phân → Server → `OK\n` | **1 chiều** (Client → Server) |
| Có dùng `threading`? | **CẢ HAI BÊN** (1 luồng phụ nhận) | Không bắt buộc | **CHỈ SERVER** (1 luồng/client) |
| Kiểu dữ liệu truyền | Chữ UTF-8 | Header UTF-8 + nội dung **nhị phân** (`rb`/`wb`) | Chữ UTF-8 |
| Điểm bẫy ăn điểm | Cờ `tu_thoat` tránh in nhầm khi tự gõ `q` | Đọc header từng byte tới `\n`, `basename`, `min(4096, con_lai)` | Bắt `ConnectionRefusedError` + `OSError` khi server tắt |

---

## 9.2. Những đoạn code có thể tái sử dụng trực tiếp giữa các đề

1. **Khung nhúng Matplotlib vào Tkinter** → Giống hệt 100% ở cả 3 đề Câu 1.
2. **Hàm kiểm tra dãy số phân cách dấu phẩy** → Dùng chung cho Đề 02 C1 (điểm `[0, 10]`) và Đề 03 C1 (nhiệt độ đúng 7 số).
3. **Khung tạo TCP Server** (`socket` → `SO_REUSEADDR` → `bind("0.0.0.0", PORT)` → `listen()` → `accept()`) → Dùng chung cho cả 3 đề Câu 2.
4. **Hàm lấy IP mặc định** (`HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"`) → Dùng chung Đề 01 C2 và Đề 03 C2.
5. **Hàm `doc_mot_dong(sock)`** → Dùng ở cả Server (đọc header) lẫn Client (đọc `OK\n`) trong Đề 02 C2.

---

## 9.3. Bản đồ biến đổi dạng bài (khi đề thi mới ra đời)

- **Từ Bài 1 (BMI + Bar)** → đổi được thành: *Tính điểm TB từng sinh viên + biểu đồ cột*, *Tính tiền điện từng hộ + biểu đồ cột*, *Quản lý cân nặng/calo mỗi ngày + biểu đồ cột*.
- **Từ Bài 3 (Điểm + Menu + Pie)** → đổi được thành: *Phân loại chi tiêu tháng + biểu đồ tròn*, *Thống kê khảo sát hài lòng (Tốt/Khá/TB/Kém) + Menu + lưu PNG*.
- **Từ Bài 5 (Nhiệt độ + Radiobutton + Line)** → đổi được thành: *Đổi tiền tệ 7 ngày (USD↔VND) + biểu đồ đường*, *Chuyển đổi đơn vị km↔mile cho 7 ngày chạy bộ + biểu đồ đường*.
- **Từ Bài 2 (Chat 1-1)** → đổi được thành: *Chat 1-1 có thêm lưu lịch sử chat ra file txt*, *Trò chơi đoán số 2 chiều*.
- **Từ Bài 4 (Gửi file TCP)** → đổi được thành: *Gửi file kèm kiểm tra dung lượng tối đa*, *Tải file từ server về client* (đảo ngược vai gửi/nhận).
- **Từ Bài 6 (Multi-client 1 chiều)** → đổi được thành: *Server ghi log nhiệt độ từ nhiều cảm biến*, *Server phản hồi lại tổng/đếm số tin cho từng client*.

---

## 9.4. Bảng nhận diện từ khóa nhanh khi đọc đề mới

| Từ khóa nhìn thấy trên đề | Chọn ngay công cụ |
| --- | --- |
| *"xếp thành hàng/cột gọn gàng"*, *"Label và Entry"* | `LabelFrame` + `grid()` |
| *"không dùng Button"*, *"đặt trong menu"* | `tk.Menu` + `add_command` + `add_cascade` |
| *"chọn một trong hai"*, *"dùng chung StringVar"* | `tk.Radiobutton` + `tk.StringVar(value=...)` |
| *"mỗi lần bấm thêm một cột"* | `ds_x = []`, `ds_y = []` ngoài hàm + `ax.bar()` + `ax.text()` |
| *"tỉ lệ phần trăm"*, *"bỏ nhóm không có ai"* | Lọc `sl > 0` + `ax.pie(..., autopct="%1.0f%%")` |
| *"xu hướng theo ngày"*, *"marker tròn"* | `ax.plot(..., marker="o")` |
| *"lưu ra file .png"* | `fig.savefig("ten.png", bbox_inches="tight")` |
| *"nói tự do"*, *"không chờ nhau trả lời"* | Mỗi bên 1 `Thread(daemon=True)` nhận tin |
| *"nhiều client đồng thời"* | `while True: accept()` + 1 `Thread(target=..., args=(conn, addr), daemon=True)` mỗi client |
| *"nhị phân"*, *"chunk 4096"*, *"tiến độ %"* | `"rb"`/`"wb"`, `doc_mot_dong()`, `recv(min(4096, con_lai))` |

---

## 9.5. Sáu mẫu code cốt lõi nên hiểu nằm lòng

Hiểu bản chất 6 mẫu ngắn này = nắm gọn **90% điểm thi**!

```python
# MẪU 1: Nhúng Matplotlib vào Tkinter
fig = Figure(figsize=(5.5, 4), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=khung_phai)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
# Khi vẽ lại: ax.clear() -> ax.bar/plot/pie(...) -> fig.tight_layout() -> canvas.draw()

# MẪU 2: Kiểm tra dãy số phân tách dấu phẩy
def parse_day_so(chuoi, min_v=None, max_v=None, so_luong_bat_buoc=None):
    chuoi = chuoi.strip()
    if not chuoi: return None, "Không được để trống!"
    phan = [p.strip() for p in chuoi.split(",")]
    if any(p == "" for p in phan): return None, "Có phần tử rỗng!"
    if so_luong_bat_buoc and len(phan) != so_luong_bat_buoc:
        return None, f"Cần đúng {so_luong_bat_buoc} giá trị!"
    kq = []
    for p in phan:
        try: v = float(p)
        except ValueError: return None, f"'{p}' không phải số!"
        if min_v is not None and v < min_v: return None, f"{v} < {min_v}"
        if max_v is not None and v > max_v: return None, f"{v} > {max_v}"
        kq.append(v)
    return kq, None

# MẪU 3: Khung tạo TCP Server chuẩn
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", PORT))
server.listen()
# conn, addr = server.accept()

# MẪU 4: Khung TCP Client chuẩn có bắt ConnectionRefusedError
HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect((HOST, PORT))
except ConnectionRefusedError:
    print("Không kết nối được tới server")
    client.close()
    sys.exit()

# MẪU 5: Vòng lặp nhận tin an toàn trong Thread
def xu_ly_client(conn, addr):
    try:
        while True:
            data = conn.recv(4096)
            if not data: break
            print(f"{addr} : {data.decode('utf-8', errors='replace')}")
    except OSError:
        pass
    finally:
        print(f"{addr} đã thoát.")
        conn.close()

# MẪU 6: Đọc dòng tiêu đề byte-by-byte + nhận đủ kich_thuoc byte
def doc_mot_dong(conn):
    buf = bytearray()
    while True:
        b = conn.recv(1)
        if not b: return None
        if b == b"\n": break
        buf.extend(b)
    return buf.decode("utf-8", errors="replace")
# con_lai = kich_thuoc
# while con_lai > 0: chunk = conn.recv(min(4096, con_lai)); ...; con_lai -= len(chunk)
```

---

# Chương 10. Luyện tập và tự kiểm tra

> **Quy tắc vàng:** Tự tay gõ code làm hết các bài bên dưới **trước** khi cuộn xuống xem phần Đáp án cuối tài liệu!

---

## 10.1. Bài tập nhỏ nhanh (mỗi bài 5 phút)

1. **(Python)** Viết hàm `phan_loai_nhiet(t)` trả về `"Lạnh"` (`< 15`), `"Mát"` (`15` đến `< 25`), `"Ấm"` (`25` đến `< 32`), `"Nóng"` (`>= 32`).
2. **(Tkinter)** Viết một cửa sổ có 1 `Label`, 1 `Entry` và 1 `Button("Kiểm tra")`: nếu nội dung là số nguyên dương chẵn thì đổi `Label` thành màu xanh lá `"Hợp lệ"`, ngược lại bật `messagebox.showerror`.
3. **(Matplotlib)** Vẽ biểu đồ cột cho `["Q1", "Q2", "Q3", "Q4"]` với doanh thu `[120, 150, 90, 200]`, có nhãn trên đầu cột và lưu ra `quy.png`.
4. **(Socket)** Sửa đoạn lỗi sau để đúng chuẩn TCP:
   ```python
   # Code lỗi để bạn tự tìm lỗi!
   s = socket.socket()
   s.bind("127.0.0.1", 60000)
   s.listen()
   conn, addr = s.accept()
   print(s.recv(4096))
   ```
5. **(Threading)** Giải thích 2 lỗi trong dòng lệnh: `threading.Thread(target=xu_ly(conn), args=(conn)).start()`
6. **(Truyền file)** Nếu tên file Client gửi lên là `"../../secret/test.txt"` và Server đang nhận trên Linux, lệnh nào giúp chỉ còn lại `"test.txt"`?

---

## 10.2. Bài tập kết hợp nhiều kiến thức (15–20 phút/bài)

- **Bài kết hợp A (Tkinter + Matplotlib + Menu + Radiobutton):** Tạo ứng dụng `"Phân tích chi tiêu"` gồm ô nhập 7 số tiền chi tiêu (`T2 → CN`), 2 `Radiobutton` (`"Biểu đồ cột"` / `"Biểu đồ đường"`), thanh Menu `"Tệp"` → `"Vẽ biểu đồ"`, `"Lưu ảnh (chitieu.png)"`, `"Thoát"`. Kiểm tra đúng 7 số `>= 0`.
- **Bài kết hợp B (Socket + Threading + Ghi log file):** Mở rộng Server multi-client (cổng `65480`) để mỗi khi nhận tin nhắn `msg` từ `(ip, port)`, vừa in ra màn hình vừa ghi nối (`"a"`, `encoding="utf-8"`) vào file `chat_log.txt`. *(Gợi ý: dùng `threading.Lock()` để 2 luồng không ghi đè nhau vào file cùng lúc!)*

---

## 10.3. Sáu bài tập biến thể của 6 câu trong 3 đề

1. **(Biến thể Đ1-C1 — Tính điểm trung bình môn):** Nhập `Tên môn`, `Điểm quá trình (40%)`, `Điểm thi (60%)` (cả hai từ `0` đến `10`). Tính `DTB = round(qt*0.4 + thi*0.6, 1)`. Đạt (`>= 5`) hay Trượt (`< 5`). Vẽ biểu đồ cột tích lũy các môn, tô màu xanh lá cho môn Đạt, màu đỏ cho môn Trượt, ghi điểm trên đầu cột.
2. **(Biến thể Đ1-C2 — Chat 1-1 có tên người dùng):** Như Đề 01 Câu 2 (cổng `65472`), nhưng khi khởi động mỗi bên nhập `ten = input("Tên của bạn: ")` và gửi tin dưới dạng `f"[{ten}] {msg}"`. Bên kia in thẳng dòng nhận được (hoặc `"Bạn kia: ..."`).
3. **(Biến thể Đ2-C1 — Thống kê đánh giá khách hàng):** Nhập dãy số sao `1` đến `5` (chỉ số nguyên!). Dùng Menu (`"Tệp"` → `"Thống kê"`, `"Lưu ảnh (danhgia.png)"`, `"Thoát"`; `"Trợ giúp"` → `"Hướng dẫn"`). Vẽ biểu đồ tròn tỉ lệ 5 mức `1 sao`..`5 sao`, bỏ mức có số lượng `0`, hiện phần trăm 1 chữ số thập phân (`%1.1f%%`).
4. **(Biến thể Đ2-C2 — Server gửi file ngược về Client):** Đảo vai ở cổng `65474`: Client gửi tên file muốn tải `ten_file\n`. Server kiểm tra `os.path.basename()`, nếu file tồn tại trong `kho_file/` thì gửi `OK|kich_thuoc\n` + nội dung nhị phân theo chunk 4096; nếu không có thì gửi `ERR\n`. Client nhận và lưu vào `tai_ve/` với tiến độ `%`.
5. **(Biến thể Đ3-C1 — Chuyển đổi quãng đường chạy bộ 7 ngày):** Nhập 7 số thực `>= 0` (T2→CN). Hai `Radiobutton`: `"km → mile"` (`mile = km * 0.621371`), `"mile → km"` (`km = mile / 0.621371`). Hiển thị `Tổng`, `Trung bình`, `Cao nhất` (làm tròn 1 chữ số). Vẽ biểu đồ đường có `marker="s"` (hình vuông), nhãn trục y ghi đơn vị (`km` hoặc `mile`).
6. **(Biến thể Đ3-C2 — Server multi-client gửi phản hồi số thứ tự):** Giống Đề 03 Câu 2 (cổng `65476`), nhưng mỗi khi Server nhận được 1 tin nhắn từ Client, Server **gửi trả lại** `"Đã nhận tin #k"` (`k` tăng dần cho riêng Client đó). Client dùng 1 `recv()` sau mỗi lần `sendall()` để in phản hồi!

---

## 10.4. ĐỀ THI THỬ TỔNG HỢP (Thời gian: 75 phút — 10,0 điểm)

> **Lưu ý:** Tự bấm đồng hồ 75 phút, đóng toàn bộ tài liệu (chỉ mở trình soạn thảo + terminal Python) để đánh giá thật năng lực của bạn!

### Câu 1 (5,0 điểm) — Quản lý doanh thu cửa hàng theo ngày (`MSSV_DeThu_Cau1.py`)
Viết chương trình Tkinter thống kê doanh thu 7 ngày (`T2 → CN`) và vẽ biểu đồ cột hoặc đường tùy chọn:
- **a) (1,25đ)** Dùng `LabelFrame("Dữ liệu doanh thu")`, bên trong có `Label("Doanh thu 7 ngày (nghìn đồng):")` + `Entry`; hai `Radiobutton` `"Cột"` và `"Đường"` chung `StringVar` (mặc định `"Cột"`); **thanh Menu** gồm `"Tệp"` (`"Phân tích"`, `"Lưu ảnh"`, `"Thoát"`) và `"Trợ giúp"` (`"Ghi chú"`). **Không dùng `Button`.**
- **b) (1,00đ)** Validate dãy không rỗng, có **đúng 7 số**, mọi giá trị `>= 0`; sai thì `messagebox.showerror` và không vẽ.
- **c) (1,25đ)** Hiển thị trên `Label` kết quả: `"Tổng: X.X | TB: Y.Y | Cao nhất: Z.Z | Thấp nhất: W.W"` (đơn vị nghìn đồng, làm tròn 1 chữ số thập phân).
- **d) (1,50đ)** Vẽ biểu đồ nhúng trong cửa sổ theo `Radiobutton` đang chọn (nếu `"Cột"`: `bar` có ghi số trên đỉnh cột; nếu `"Đường"`: `plot` có `marker="o"`). Trục x `T2..CN`, nhãn trục y `"Nghìn đồng"`, tiêu đề `"Doanh thu 7 ngày"`. Menu `"Lưu ảnh"` lưu ra `doanhthu.png`.

*Dữ liệu mẫu:* `120, 150, 135, 180, 210, 250, 195` → `Tổng: 1240.0 | TB: 177.1 | Cao nhất: 250.0 | Thấp nhất: 120.0`.

### Câu 2 (5,0 điểm) — Hệ thống gửi thông báo từ nhiều máy trạm (`MSSV_DeThu_server.py`, `MSSV_DeThu_client.py`)
Viết chương trình mạng TCP cổng **`65481`** gồm Server và nhiều Client:
- **a) (1,25đ)** Server `bind(("0.0.0.0", 65481))`, `listen()`, lặp `accept()` trong `while True`. Khi client mới vào in `"Client mới: (ip, port)"`.
- **b) (1,25đ)** Mỗi client một luồng phụ `threading.Thread(target=..., args=(conn, addr), daemon=True)`. Luồng đó nhận tin UTF-8, in `"(ip, port) gửi: <nội dung>"`, và **gửi phản hồi** `"OK\n"` về client. Khi client thoát (`b""` hoặc `OSError`) thì in `"(ip, port) ngắt kết nối."` và đóng `conn`.
- **c) (1,25đ)** Client lấy IP từ `sys.argv[1]` (mặc định `127.0.0.1`), bắt `ConnectionRefusedError` in `"Không kết nối được tới server"`. Khi kết nối được in `"Đã kết nối. Nhập thông báo (gõ exit để thoát)"`.
- **d) (1,25đ)** Vòng lặp `input()`: bỏ qua câu rỗng; gõ `exit` đóng socket thoát; câu khác gửi UTF-8 và nhận phản hồi in `"Server: OK"`. Nếu server tắt giữa chừng in `"Mất kết nối với server"` và thoát gọn.

---

## 10.5. Đáp án & Lời giải chi tiết

### Đáp án mục 10.1 (Bài tập nhỏ nhanh)
1.
```python
def phan_loai_nhiet(t):
    if t < 15: return "Lạnh"
    elif t < 25: return "Mát"
    elif t < 32: return "Ấm"
    else: return "Nóng"
```
4. Có **3 lỗi**: (1) thiếu `AF_INET, SOCK_STREAM` (mặc định vẫn là TCP nhưng nên ghi rõ), (2) `s.bind(("127.0.0.1", 60000))` phải truyền **tuple 1 tham số** (có 2 cặp ngoặc!), (3) phải gọi **`conn.recv(4096)`**, KHÔNG phải `s.recv(4096)`.
5. Có **2 lỗi**: (1) `target=xu_ly(conn)` có cặp `()` nên hàm chạy ngay trên luồng chính — phải là `target=xu_ly`; (2) `args=(conn)` thiếu dấu phẩy — phải là `args=(conn,)`.
6. `os.path.basename("../../secret/test.txt")` → `"test.txt"`. (Nếu muốn chặn cả `\`: `os.path.basename(ten.replace("\\", "/"))`.)

### Lời giải Đề thi thử — Câu 1 (`MSSV_DeThu_Cau1.py`)

```python
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

NGAY = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
da_ve = False


def doc_doanh_thu():
    chuoi = entry_dt.get().strip()
    if not chuoi:
        messagebox.showerror("Lỗi", "Vui lòng nhập doanh thu 7 ngày!")
        return None
    cac_phan = chuoi.split(",")
    if len(cac_phan) != 7:
        messagebox.showerror("Lỗi", f"Cần nhập đúng 7 giá trị (hiện có {len(cac_phan)})!")
        return None
    kq = []
    for p in cac_phan:
        p = p.strip()
        if not p:
            messagebox.showerror("Lỗi", "Có phần tử rỗng giữa các dấu phẩy!")
            return None
        try:
            so = float(p)
        except ValueError:
            messagebox.showerror("Lỗi", f"'{p}' không phải là số!")
            return None
        if so < 0:
            messagebox.showerror("Lỗi", "Doanh thu phải >= 0!")
            return None
        kq.append(so)
    return kq


def phan_tich():
    global da_ve
    ds = doc_doanh_thu()
    if ds is None:
        return

    tong = round(sum(ds), 1)
    tb = round(sum(ds) / len(ds), 1)
    cao = round(max(ds), 1)
    thap = round(min(ds), 1)
    lbl_kq.config(text=f"Tổng: {tong:.1f} | TB: {tb:.1f} | Cao nhất: {cao:.1f} | Thấp nhất: {thap:.1f}")

    ax.clear()
    if loai_bieu_do.get() == "cot":
        x = list(range(len(NGAY)))
        ax.bar(x, ds, color="C0")
        ax.set_xticks(x)
        ax.set_xticklabels(NGAY)
        max_v = max(ds)
        ax.set_ylim(0, max_v * 1.15 if max_v > 0 else 10)
        for i, v in enumerate(ds):
            ax.text(i, v, f"{v:.1f}", ha="center", va="bottom")
    else:
        ax.plot(NGAY, ds, marker="o", color="C0")

    ax.set_title("Doanh thu 7 ngày")
    ax.set_ylabel("Nghìn đồng")
    fig.tight_layout()
    canvas.draw()
    da_ve = True


def luu_anh():
    if not da_ve:
        messagebox.showerror("Lỗi", "Hãy chọn 'Tệp → Phân tích' trước khi lưu ảnh!")
        return
    fig.savefig("doanhthu.png", dpi=100, bbox_inches="tight")
    messagebox.showinfo("Thành công", "Đã lưu doanhthu.png")


root = tk.Tk()
root.title("Quản lý doanh thu")

menubar = tk.Menu(root)
menu_tep = tk.Menu(menubar, tearoff=0)
menu_tep.add_command(label="Phân tích", command=phan_tich)
menu_tep.add_command(label="Lưu ảnh", command=luu_anh)
menu_tep.add_separator()
menu_tep.add_command(label="Thoát", command=root.destroy)
menubar.add_cascade(label="Tệp", menu=menu_tep)

menu_giup = tk.Menu(menubar, tearoff=0)
menu_giup.add_command(
    label="Ghi chú",
    command=lambda: messagebox.showinfo("Ghi chú", "Nhập 7 số >= 0 cách nhau bởi dấu phẩy."),
)
menubar.add_cascade(label="Trợ giúp", menu=menu_giup)
root.config(menu=menubar)

khung = tk.LabelFrame(root, text="Dữ liệu doanh thu", padx=10, pady=8)
khung.pack(fill=tk.X, padx=10, pady=8)

tk.Label(khung, text="Doanh thu 7 ngày (nghìn đồng):").grid(row=0, column=0, sticky="w")
entry_dt = tk.Entry(khung, width=40)
entry_dt.grid(row=0, column=1, padx=8, sticky="ew")

tk.Label(khung, text="Loại biểu đồ:").grid(row=1, column=0, sticky="w", pady=4)
loai_bieu_do = tk.StringVar(value="cot")
khung_rb = tk.Frame(khung)
khung_rb.grid(row=1, column=1, sticky="w", padx=8)
tk.Radiobutton(khung_rb, text="Cột", variable=loai_bieu_do, value="cot").pack(side=tk.LEFT, padx=(0, 10))
tk.Radiobutton(khung_rb, text="Đường", variable=loai_bieu_do, value="duong").pack(side=tk.LEFT)

lbl_kq = tk.Label(khung, text="")
lbl_kq.grid(row=2, column=0, columnspan=2, pady=6)
khung.columnconfigure(1, weight=1)

khung_bd = tk.Frame(root)
khung_bd.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
fig = Figure(figsize=(5.6, 3.8), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=khung_bd)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

root.mainloop()
```

### Lời giải Đề thi thử — Câu 2

**Server (`MSSV_DeThu_server.py`):**
```python
import socket
import threading

HOST = "0.0.0.0"
PORT = 65481


def xu_ly_client(conn, addr):
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break
            tin = data.decode("utf-8", errors="replace")
            print(f"{addr} gửi: {tin}")
            conn.sendall(b"OK\n")
    except OSError:
        pass
    finally:
        print(f"{addr} ngắt kết nối.")
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Server thông báo đang chờ tại cổng {PORT}...")
    try:
        while True:
            conn, addr = server.accept()
            print(f"Client mới: {addr}")
            threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print("\nĐã dừng server.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
```

**Client (`MSSV_DeThu_client.py`):**
```python
import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = 65481


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
    except ConnectionRefusedError:
        print("Không kết nối được tới server")
        client.close()
        return

    print("Đã kết nối. Nhập thông báo (gõ exit để thoát)")
    try:
        while True:
            try:
                msg = input()
            except EOFError:
                break
            if msg == "exit":
                break
            if not msg.strip():
                continue
            try:
                client.sendall(msg.encode("utf-8"))
                phan_hoi = client.recv(1024)
                if not phan_hoi:
                    print("Mất kết nối với server")
                    break
                print(f"Server: {phan_hoi.decode('utf-8', errors='replace').strip()}")
            except OSError:
                print("Mất kết nối với server")
                break
    finally:
        client.close()


if __name__ == "__main__":
    main()
```

---

> **Lời kết:** Bạn đã hoàn thành trọn bộ tài liệu 10 chương! Trước ngày thi, hãy mở lại mục **9.5 (Sáu mẫu code cốt lõi)** và chạy thử lại 6 bài trong [07_SIX_EXERCISES_SOLUTIONS.md](./07_SIX_EXERCISES_SOLUTIONS.md) ít nhất một lần không nhìn đáp án. Chúc bạn làm bài thật bình tĩnh và đạt điểm tuyệt đối 10/10!

---
