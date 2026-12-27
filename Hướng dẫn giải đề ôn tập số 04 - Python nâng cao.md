# Hướng dẫn giải đề ôn tập số 04: Python nâng cao

Tài liệu ôn tập · 27/12/2026

## Chuẩn bị

- Python 3 có Tkinter (bản cài từ python.org trên Windows thường có sẵn).
- Cài matplotlib (từ bản 3.4): `pip install matplotlib`
- Đặt tên file theo đề: `MSV_ho_ten_cau1.py`, `msv_ho_ten_client.py`, `msv_ho_ten_server.py` (thay bằng mã sinh viên và họ tên thật).

Câu 2 đã được chạy thử (gửi file 10.000 byte và ngắt giữa chừng). Giao diện câu 1 **chưa được chạy thử** vì môi trường soạn bài không có Tkinter, bạn cần chạy và so với hình mẫu.

Thời gian làm bài 75 phút, gợi ý: 35 phút câu 1, 30 phút câu 2, 10 phút kiểm tra.

## Câu 1: Tính tiền điện theo bậc (5 điểm)

### Cách làm

Làm theo thứ tự sau, chạy thử sau mỗi bước để không bị dồn lỗi:

1. Khai báo bảng giá và viết hàm chia bậc (chưa cần giao diện).
2. Dựng cửa sổ, ô nhập, ô tích, nút bấm, nhãn kết quả (ý a).
3. Kiểm tra dữ liệu nhập (ý b).
4. Tính tiền và hiện kết quả (ý c).
5. Nhúng biểu đồ (ý d).

Các đoạn code dưới đây được trình bày theo **thứ tự trong file**. Chép lần lượt từ trên xuống là được chương trình hoàn chỉnh.

### Đoạn 1: Thư viện và bảng giá

```python
import tkinter as tk
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# (số kWh tối đa của bậc, đơn giá). None = không giới hạn
BAC_DIEN = [(50, 1800), (50, 1900), (100, 2200), (None, 2800)]
```

- `messagebox` phải import riêng, `import tkinter` không tự nạp nó.
- `Figure` là tờ giấy để vẽ, `FigureCanvasTkAgg` đưa tờ giấy đó vào cửa sổ Tkinter.
- Bảng giá để trong một danh sách: đổi giá chỉ cần sửa một chỗ.

### Đoạn 2: Chia bậc (ý c)

```python
def chia_bac(so_kwh):
    """Trả về danh sách tiền của 4 bậc (chưa VAT)."""
    tien_bac = []
    con_lai = so_kwh
    for gioi_han, don_gia in BAC_DIEN:
        dung = con_lai if gioi_han is None else min(con_lai, gioi_han)
        tien_bac.append(dung * don_gia)
        con_lai -= dung
    return tien_bac
```

- `con_lai` là số kWh chưa được tính tiền.
- `for gioi_han, don_gia in BAC_DIEN` tách mỗi cặp thành hai biến.
- `min(con_lai, gioi_han)`: lấy đủ bậc nếu còn nhiều, lấy phần còn lại nếu còn ít. Khi hết kWh thì các bậc sau bằng 0.

Ví dụ với 250 kWh:

| Bậc | kWh dùng | Còn lại | Tiền (đồng) |
| --- | --- | --- | --- |
| 1 | 50 | 200 | 90.000 |
| 2 | 50 | 150 | 95.000 |
| 3 | 100 | 50 | 220.000 |
| 4 | 50 | 0 | 140.000 |

Tổng 545.000 đồng, cộng 8% VAT là 588.600 đồng.

### Đoạn 3: Vẽ biểu đồ (ý d)

```python
def ve_bieu_do(tien_bac):
    ax.clear()                                      # xóa hình cũ
    cot = ax.bar(["Bậc 1", "Bậc 2", "Bậc 3", "Bậc 4"], tien_bac)
    ax.set_title("Tiền điện từng bậc (chưa VAT)")
    ax.set_ylabel("Tiền (đồng)")
    ax.ticklabel_format(axis="y", style="plain")    # không dùng dạng 1e5
    ax.margins(y=0.1)                               # chừa chỗ ghi số
    if var_hien_so.get():
        ax.bar_label(cot, labels=[str(t) for t in tien_bac])
    fig.tight_layout()
    canvas.draw()
```

- `ax` là vùng vẽ. `ax.clear()` xóa cả cột, tiêu đề và nhãn, nên phải đặt lại tiêu đề sau đó.
- `ax.bar(tên, giá_trị)` vẽ cột và trả về đối tượng `cot` để `bar_label` ghi số lên.
- `tight_layout()` căn lề để chữ không bị cắt.
- `canvas.draw()` cập nhật hình lên cửa sổ. Thiếu dòng này thì màn hình có thể không đổi.

### Đoạn 4: Xử lý nút bấm (ý b, c, d)

```python
def tinh_tien():
    # b) Kiểm tra dữ liệu
    try:
        cu = int(ent_cu.get())
        moi = int(ent_moi.get())
    except ValueError:
        messagebox.showerror("Lỗi", "Chỉ số phải là số nguyên!")
        return
    if cu < 0:
        messagebox.showerror("Lỗi", "Chỉ số cũ không được âm!")
        return
    if moi < cu:
        messagebox.showerror("Lỗi", "Chỉ số mới phải lớn hơn hoặc bằng chỉ số cũ!")
        return

    # c) Tính tiền
    so_kwh = moi - cu
    tien_bac = chia_bac(so_kwh)
    tong = sum(tien_bac)
    if var_vat.get():
        tong = round(tong * 108 / 100)
        ghi_chu = "gồm 8% VAT"
    else:
        ghi_chu = "chưa VAT"
    lbl_kq.config(text=f"Tiêu thụ: {so_kwh} kWh; tiền điện: {tong:,} đồng ({ghi_chu})")

    # d) Vẽ biểu đồ
    ve_bieu_do(tien_bac)
```

- `ent_cu.get()` luôn trả về chuỗi, phải đổi bằng `int()`. Chuỗi rỗng, chữ hoặc `12.5` gây `ValueError`.
- `return` dừng hàm ngay, đúng yêu cầu sai thì không tính.
- `round()` làm tròn về số nguyên đồng.
- `{tong:,}` thêm dấu phẩy hàng nghìn.
- `lbl_kq.config(text=...)` đổi nội dung nhãn đã có.

### Đoạn 5: Giao diện (ý a)

```python
# ---------------- Giao diện ----------------
root = tk.Tk()
root.title("Tính tiền điện")

khung = tk.LabelFrame(root, text="Chỉ số công tơ", padx=10, pady=5)
khung.pack(fill="x", padx=10, pady=10)

tk.Label(khung, text="Chỉ số cũ (kWh):").grid(row=0, column=0, sticky="w", pady=5)
ent_cu = tk.Entry(khung)
ent_cu.grid(row=0, column=1, sticky="w")

tk.Label(khung, text="Chỉ số mới (kWh):").grid(row=1, column=0, sticky="w", pady=5)
ent_moi = tk.Entry(khung)
ent_moi.grid(row=1, column=1, sticky="w")

var_vat = tk.BooleanVar(value=True)
var_hien_so = tk.BooleanVar(value=True)
tk.Checkbutton(khung, text="Tính 8% VAT", variable=var_vat).grid(row=2, column=0)
tk.Checkbutton(khung, text="Hiện số trên cột", variable=var_hien_so).grid(
    row=2, column=1, sticky="w")

tk.Button(khung, text="Tính tiền", command=tinh_tien).grid(
    row=3, column=0, columnspan=2, pady=5)

lbl_kq = tk.Label(khung, text="")
lbl_kq.grid(row=4, column=0, columnspan=2, sticky="w")

fig = Figure(figsize=(5.5, 3.5), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=(0, 10))

root.mainloop()
```

- `grid` xếp widget theo hàng `row` và cột `column`. `sticky="w"` dán sang trái, `columnspan=2` chiếm hai cột.
- Viết `ent_cu = tk.Entry(khung)` rồi mới `.grid()` ở dòng sau. Nếu viết gộp một dòng thì biến nhận `None`.
- `BooleanVar(value=True)` làm ô được tích sẵn.
- `command=tinh_tien` không có ngoặc: truyền hàm để gọi khi bấm.
- `add_subplot(111)` tạo một vùng vẽ duy nhất.
- `root.mainloop()` giữ cửa sổ mở và chờ thao tác, phải đặt cuối file.

### Kiểm tra trước khi nộp

| Nhập (cũ, mới) | Kết quả mong đợi |
| --- | --- |
| 1200, 1450, có VAT | 588,600 đồng |
| 1200, 1450, bỏ VAT | 545,000 đồng |
| 100, 100 | 0 đồng |
| 0, 50, bỏ VAT | 90,000 đồng |
| abc, 100 | Báo lỗi |
| -5, 100 | Báo lỗi |
| 200, 100 | Báo lỗi |

## Câu 2: Gửi file bằng TCP (5 điểm)

### Ý tưởng

Server chạy trước và chờ. Client kết nối, gửi một dòng tiêu đề, rồi gửi nội dung file.

```text
Client -> Server : ten_file|kich_thuoc\n
Client -> Server : đúng kich_thuoc byte nội dung
Server -> Client : OK\n
```

TCP là một dòng byte liên tục, không tự đánh dấu đâu là hết một tin. Vì vậy ký tự `\n` cho biết hết tiêu đề, còn `kich_thuoc` cho biết hết file.

### Cách làm

1. Viết khung server: `socket`, `bind`, `listen`, `accept`.
2. Viết client: `connect`, gửi tiêu đề, gửi file theo khối.
3. Server đọc tiêu đề rồi nhận đủ số byte.
4. Thêm phản hồi OK và in tiến độ.
5. Thêm phần chống đường dẫn xấu và xử lý ngắt kết nối.

### Server, đoạn 1: Cấu hình và đọc tiêu đề (ý c)

```python
import os
import socket

HOST = "0.0.0.0"
PORT = 65476
THU_MUC = "da_nhan"


def doc_tieu_de(conn):
    """Đọc từng byte đến khi gặp '\n' để không đọc lấn sang nội dung file."""
    du_lieu = b""
    while not du_lieu.endswith(b"\n"):
        b = conn.recv(1)
        if not b:
            raise ConnectionError
        du_lieu += b
        if len(du_lieu) > 4096:
            raise ValueError("tiêu đề quá dài")
    return du_lieu[:-1].decode("utf-8")
```

- `0.0.0.0` nghĩa là nhận kết nối trên mọi card mạng của máy.
- `recv` trả về kiểu `bytes`. Trả về rỗng nghĩa là bên kia đã đóng kết nối.
- `du_lieu[:-1]` bỏ ký tự xuống dòng, `decode` đổi sang chuỗi (giữ được tên tiếng Việt).
- Giới hạn 4096 byte tránh client gửi mãi không xuống dòng.

### Server, đoạn 2: Nhận file (ý c, d)

```python
def nhan_file(conn):
    ten_file, kich_thuoc = doc_tieu_de(conn).rsplit("|", 1)
    con_lai = int(kich_thuoc)
    # đổi '\' thành '/' để chặn cả đường dẫn kiểu Windows
    ten_file = os.path.basename(ten_file.replace("\\", "/"))
    if ten_file in ("", ".", "..") or con_lai < 0:
        raise ValueError("tiêu đề không hợp lệ")

    duong_dan = os.path.join(THU_MUC, ten_file)
    try:
        with open(duong_dan, "wb") as f:
            while con_lai > 0:
                khoi = conn.recv(min(4096, con_lai))
                if not khoi:                  # client đã đóng kết nối
                    raise ConnectionError
                f.write(khoi)
                con_lai -= len(khoi)
    except ConnectionError:
        os.remove(duong_dan)                  # bỏ file nhận dở
        raise

    conn.sendall(b"OK\n")
    print("Đã nhận:", duong_dan)
```

- `rsplit("|", 1)` cắt một lần từ bên phải.
- `basename` chỉ giữ tên file: `../../a.txt` thành `a.txt`.
- `min(4096, con_lai)` không cho đọc quá kích thước file.
- Trừ `len(khoi)` chứ không trừ 4096, vì một lần `recv` có thể nhận ít hơn.
- `raise` trong `except` chuyển lỗi lên hàm `main` để in thông báo. File nhận dở được xóa (đề không bắt buộc).

### Server, đoạn 3: Vòng lặp chính (ý c, d)

```python
def main():
    os.makedirs(THU_MUC, exist_ok=True)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"Server đang chờ ở cổng {PORT}...")
        while True:
            conn, dia_chi = s.accept()
            with conn:
                print("Kết nối từ", dia_chi)
                try:
                    nhan_file(conn)
                except ConnectionError:
                    print("Lỗi: client ngắt kết nối giữa chừng")
                except (ValueError, OSError) as e:
                    print("Lỗi:", e)


if __name__ == "__main__":
    main()
```

- `AF_INET` là IPv4, `SOCK_STREAM` là TCP.
- `SO_REUSEADDR` giúp chạy lại server mà ít bị báo cổng đang bận (chủ yếu trên Linux).
- `accept()` đứng chờ, trả về socket riêng `conn` cho từng client.
- `try` nằm trong `while True` nên lỗi của một client không làm server dừng.
- `ConnectionError` phải bắt trước `OSError`, vì nó là trường hợp con của `OSError`.

### Client, đoạn 1: Gửi file (ý a, b)

```python
import os
import socket
import sys

HOST = "127.0.0.1"   # đổi thành IP của server nếu chạy 2 máy
PORT = 65476


def gui_file(duong_dan):
    ten_file = os.path.basename(duong_dan)
    kich_thuoc = os.path.getsize(duong_dan)

    with open(duong_dan, "rb") as f, \
         socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(f"{ten_file}|{kich_thuoc}\n".encode("utf-8"))

        da_gui = 0
        while da_gui < kich_thuoc:
            khoi = f.read(min(4096, kich_thuoc - da_gui))
            if not khoi:
                break
            s.sendall(khoi)
            da_gui += len(khoi)
            print(f"Đã gửi {da_gui * 100 // kich_thuoc}%")

        # chờ xác nhận, đọc đến khi gặp '\n'
        phan_hoi = b""
        while not phan_hoi.endswith(b"\n"):
            b = s.recv(1024)
            if not b:
                break
            phan_hoi += b

    if phan_hoi.strip() == b"OK":
        print("Server: OK")
    else:
        print("Lỗi: server không xác nhận")
```

- `"rb"` đọc đúng từng byte, dùng được cho ảnh, PDF, file nén.
- `f.read(4096)` mỗi lần chỉ nạp một khối, không đọc cả file vào bộ nhớ.
- `sendall` gửi cho đến hết dữ liệu, còn `send` có thể chỉ gửi một phần.
- `//` là chia lấy phần nguyên, cho ra số phần trăm chẵn.

### Client, đoạn 2: Nhận tham số dòng lệnh (ý a)

```python
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Cách dùng: python msv_ho_ten_client.py <đường_dẫn_file>")
        sys.exit(1)
    if not os.path.isfile(sys.argv[1]):
        print("Lỗi: không tìm thấy file")
        sys.exit(1)
    try:
        gui_file(sys.argv[1])
    except OSError as e:
        print("Lỗi:", e)
        sys.exit(1)
```

- `sys.argv[0]` là tên chương trình, `sys.argv[1]` là đường dẫn file.
- Kiểm tra trước để không bị lỗi khó đọc khi thiếu tham số hoặc gõ sai tên.
- `except OSError` bắt cả trường hợp server chưa chạy.

### Chạy thử

Mở hai terminal trong thư mục chứa code:

```bash
# Terminal 1
python msv_ho_ten_server.py

# Terminal 2
python msv_ho_ten_client.py tai_lieu.pdf
```

- File nhận được nằm trong `da_nhan/` và mở được như file gốc.
- Gửi lần hai mà không khởi động lại server.
- Để thử ngắt giữa chừng, gửi một file lớn rồi nhấn Ctrl+C ở client.

## Lỗi hay gặp

| Hiện tượng | Nguyên nhân và cách sửa |
| --- | --- |
| `No module named matplotlib` | Chưa cài: `pip install matplotlib` |
| Bấm nút không có gì, hoặc hàm chạy ngay khi mở | Viết `command=tinh_tien()`, hãy bỏ ngoặc |
| Biểu đồ không đổi | Quên `canvas.draw()` |
| `ConnectionRefusedError` | Server chưa chạy hoặc sai IP, cổng |
| `Address already in use` | Server cũ còn chạy, hãy tắt nó |
| File nhận bị thiếu | Chỉ gọi `recv` một lần, phải lặp đến đủ kích thước |
