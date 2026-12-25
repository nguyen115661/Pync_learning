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
