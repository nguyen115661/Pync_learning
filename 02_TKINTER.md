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
