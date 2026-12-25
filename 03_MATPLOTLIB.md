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
