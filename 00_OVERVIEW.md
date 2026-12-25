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
