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
