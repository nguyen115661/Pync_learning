# Hướng dẫn giải Đề ôn tập số 02 và số 03 – Lập trình Python nâng cao

Dành cho người mới bắt đầu: mỗi câu chia thành các bước nhỏ theo đúng thang điểm, có bản code hoàn chỉnh, kịch bản kiểm thử và bảng lỗi thường gặp.

## Trước khi bắt đầu

**Cách làm.** Với mỗi câu: đọc đề, chia việc theo các mục a, b, c, d, làm xong mục nào chạy thử mục đó, cuối cùng đối chiếu với bản code hoàn chỉnh. Hãy gõ tay thay vì dán, rồi cố tình phá (bỏ `canvas.draw()`, đổi cổng, tắt server giữa chừng) để thấy lỗi bằng mắt mình.

**Tên file.** Đề yêu cầu `MSV_ho_ten_cau1.py` cho Câu 1 và `msv_ho_ten_server.py`, `msv_ho_ten_client.py` cho Câu 2. Thay msv và ho\_ten bằng thông tin thật. Câu 2 của hai đề dùng cùng tên file, nên hãy đặt mỗi đề vào một thư mục riêng để khỏi ghi đè lên nhau.

**Môi trường.** Giống đề 01: Python 3.8 trở lên, `pip install matplotlib`, trên Linux cần `sudo apt install python3-tk`. Các câu có biểu đồ nhúng dùng `Figure` và `FigureCanvasTkAgg`, không dùng `plt.show()` vì nó mở cửa sổ riêng.

**Ba mẫu hình lặp lại trong cả hai đề**, nắm được là làm nhanh:

- **Callback:** `command=tên_hàm` không có dấu ngoặc. Ta đưa hàm cho Tkinter để nó gọi khi cần.
- **Biểu đồ nhúng:** tạo `Figure`, `Axes`, `Canvas` một lần; mỗi lần cập nhật thì `ax.clear()`, vẽ lại, rồi `canvas.draw()`.
- **Lời gọi chặn:** `accept()`, `recv()`, `input()` đều đứng chờ. Việc nào chờ độc lập thì cần luồng riêng, hoặc phải thiết kế giao thức để biết lúc nào nên chờ cái gì.

## Phần A. Đề số 02

### Câu 1: Thống kê điểm thi, biểu đồ tròn (5 điểm)

#### Bước 0: Chia việc

| Mục | Điểm | Việc phải làm |
| --- | --- | --- |
| a | 0,75 | Một Label Dãy điểm và một Entry |
| b | 1,0 | Kiểm tra dãy không rỗng, mọi phần tử là số từ 0 đến 10, sai thì showerror |
| c | 2,0 | Đếm theo xếp loại (đúng tại mốc 8, 6.5, 5), vẽ biểu đồ tròn nhúng có nhãn, phần trăm, bỏ loại trống, tiêu đề ghi tổng |
| d | 1,25 | Thanh Menu: Tệp (Thống kê, Lưu ảnh, Thoát), Trợ giúp (Cách xếp loại) |

Điểm khác với đề 01: **không có Button**. Mọi chức năng nằm trong Menu và vẫn dùng tham số `command`.

#### Bước 1 (mục a): Khung nhập

Hình mẫu có một `LabelFrame` ở trên chứa Label và Entry, biểu đồ ở dưới. Hai khung xếp bằng `pack`, còn bên trong khung nhập xếp bằng `grid`. Hai cách xếp này dùng được cùng lúc vì chúng nằm ở **hai container khác nhau**; điều cấm là trộn `pack` và `grid` trong cùng một container.

```python
khung_nhap = tk.LabelFrame(root, text='Điểm thi (cách nhau bởi dấu phẩy)')
khung_nhap.pack(fill='x', padx=10, pady=10)
tk.Label(khung_nhap, text='Dãy điểm:').grid(row=0, column=0, padx=5, pady=5)
o_diem = tk.Entry(khung_nhap, width=60)
o_diem.grid(row=0, column=1, padx=5, pady=5)
```

Nhớ quy tắc từ đề 01: `o_diem` cần `.get()` về sau nên tạo ở một dòng, `grid` ở dòng khác.

#### Bước 2 (mục d): Thanh Menu

Menu có ba lớp: thanh menu, các menu thả xuống, các mục. Mỗi lớp lấy lớp trên làm cha.

```python
menubar = tk.Menu(root)

menu_tep = tk.Menu(menubar, tearoff=0)
menu_tep.add_command(label='Thống kê', command=thong_ke)
menu_tep.add_command(label='Lưu ảnh', command=luu_anh)
menu_tep.add_separator()
menu_tep.add_command(label='Thoát', command=root.destroy)
menubar.add_cascade(label='Tệp', menu=menu_tep)

menu_tg = tk.Menu(menubar, tearoff=0)
menu_tg.add_command(label='Cách xếp loại', command=cach_xep_loai)
menubar.add_cascade(label='Trợ giúp', menu=menu_tg)

root.config(menu=menubar)
```

- `tearoff=0` bỏ đường nét đứt ở đầu menu (tính năng cũ cho phép xé menu ra thành cửa sổ rời).
- `add_cascade` gắn một menu thả xuống vào thanh menu; `add_command` thêm một mục có hành động.
- `root.config(menu=menubar)` là dòng làm thanh menu hiện lên. Thiếu dòng này thì không thấy gì.
- `command=root.destroy` cũng là truyền hàm, không có ngoặc.

#### Bước 3 (mục b): Kiểm tra dãy điểm

Ý tưởng: tách chuỗi theo dấu phẩy, cắt khoảng trắng từng phần, đổi sang số, kiểm tra khoảng. Gói tất cả vào **một hàm trả về danh sách điểm hợp lệ, hoặc `None` nếu có lỗi**. Cách này giúp hàm gọi nó chỉ cần hỏi một câu: có dữ liệu hợp lệ không?

```python
chuoi = o_diem.get().strip()
if chuoi == '':
    messagebox.showerror('Lỗi', 'Dãy điểm không được để trống')
    return None
```

Vòng lặp kiểm tra từng phần tử có hai lớp, giống đề 01: `try/except ValueError` cho việc đổi kiểu, rồi `if not (0 <= d <= 10)` cho khoảng. Viết dạng phủ định của điều kiện hợp lệ để `nan` không lọt qua.

Các ca đáng nghĩ đến: `8,,7` (phần tử rỗng), `8, 7,` (dấu phẩy thừa ở cuối). Cả hai cho chuỗi rỗng, `float('')` báo `ValueError`, nên được bắt tự nhiên mà không cần code riêng.

#### Bước 4 (mục c, phần 1): Xếp loại đúng tại các mốc

Câu hỏi của đề: điểm đúng 8 là Giỏi hay Khá? Đề nói Giỏi là từ 8 trở lên, nên dùng `>=`. Viết theo thứ tự giảm dần để mỗi nhánh chỉ cần một điều kiện:

```python
def xep_loai(d):
    if d >= 8:
        return 'Giỏi'
    elif d >= 6.5:
        return 'Khá'
    elif d >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'
```

Đếm bằng từ điển. Từ điển giữ thứ tự chèn (Python 3.7 trở lên), nên thứ tự Giỏi, Khá, Trung bình, Yếu được giữ nguyên cho biểu đồ:

```python
dem = {'Giỏi': 0, 'Khá': 0, 'Trung bình': 0, 'Yếu': 0}
for d in ds:
    dem[xep_loai(d)] += 1
```

#### Bước 5 (mục c, phần 2): Biểu đồ tròn nhúng

Phần nhúng giống hệt đề 01: `Figure`, `add_subplot`, `FigureCanvasTkAgg`, `pack`. Chỉ có lệnh vẽ đổi từ `bar` sang `pie`.

```python
ten = [k for k in dem if dem[k] > 0]
so_luong = [dem[k] for k in ten]
mau = [MAU[k] for k in ten]

ax.clear()
ax.pie(so_luong, labels=ten, colors=mau, autopct='%1.0f%%', startangle=90)
ax.set_title(f'Tỉ lệ xếp loại ({len(ds)} sinh viên)')
canvas.draw()
```

- **Bỏ loại không có ai:** hai dòng đầu lọc ra những loại có số lượng lớn hơn 0. Nếu để lại, lát 0% vẫn có nhãn và đè lên các nhãn khác.
- `autopct='%1.0f%%'` in phần trăm làm tròn đến số nguyên, giống hình mẫu (30%, 20%). `%%` là cách viết dấu phần trăm thật.
- `startangle=90` cho lát đầu tiên bắt đầu từ đỉnh, đúng như hình mẫu. Dùng dict `MAU` gán màu theo **tên loại** để màu không đổi khi có loại bị bỏ.
- Tiêu đề lấy `len(ds)`, tức tổng số sinh viên, không phải tổng số lát.

#### Bước 6: Lưu ảnh và các hộp thoại

Hàm `luu_anh` chỉ có ý nghĩa khi đã có biểu đồ, nên cần một biến nhớ trạng thái:

```python
da_ve = False

def thong_ke():
    global da_ve      # vì bên dưới GÁN LẠI da_ve
    ...
    da_ve = True

def luu_anh():
    if not da_ve:     # chỉ ĐỌC nên không cần global
        messagebox.showwarning('Chưa có biểu đồ', 'Hãy chọn Tệp > Thống kê trước.')
        return
    fig.savefig('thongke.png', dpi=100)
    messagebox.showinfo('Đã lưu', 'Đã lưu ảnh thongke.png')
```

Quy tắc `global`: **gán** (`=`) cho biến toàn cục bên trong hàm thì phải khai báo `global`, nếu không Python hiểu đó là biến cục bộ mới và báo `UnboundLocalError` khi bạn đọc nó trước lúc gán. Chỉ đọc hoặc gọi `append` thì không cần.

`fig.savefig` lưu ảnh của chính `Figure` đang nhúng; nó lưu vào thư mục đang chạy chương trình.

#### Bước 7: Bản hoàn chỉnh (MSV\_ho\_ten\_cau1.py)

```python
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

MAU = {'Giỏi': 'tab:green', 'Khá': 'tab:blue',
       'Trung bình': 'tab:orange', 'Yếu': 'tab:red'}
da_ve = False


def xep_loai(d):
    if d >= 8:
        return 'Giỏi'
    elif d >= 6.5:
        return 'Khá'
    elif d >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'


def doc_diem():
    # Trả về danh sách điểm hợp lệ, hoặc None nếu có lỗi (đã báo lỗi)
    chuoi = o_diem.get().strip()
    if chuoi == '':
        messagebox.showerror('Lỗi', 'Dãy điểm không được để trống')
        return None
    ds = []
    for phan in chuoi.split(','):
        try:
            d = float(phan.strip())
        except ValueError:
            messagebox.showerror('Lỗi', 'Phần tử không phải số: ' + repr(phan.strip()))
            return None
        if not (0 <= d <= 10):
            messagebox.showerror('Lỗi', f'Điểm {d} nằm ngoài khoảng từ 0 đến 10')
            return None
        ds.append(d)
    return ds


def thong_ke():
    global da_ve
    ds = doc_diem()
    if ds is None:
        return
    dem = {'Giỏi': 0, 'Khá': 0, 'Trung bình': 0, 'Yếu': 0}
    for d in ds:
        dem[xep_loai(d)] += 1
    ten = [k for k in dem if dem[k] > 0]
    so_luong = [dem[k] for k in ten]
    mau = [MAU[k] for k in ten]

    ax.clear()
    ax.pie(so_luong, labels=ten, colors=mau, autopct='%1.0f%%', startangle=90)
    ax.set_title(f'Tỉ lệ xếp loại ({len(ds)} sinh viên)')
    canvas.draw()
    da_ve = True


def luu_anh():
    if not da_ve:
        messagebox.showwarning('Chưa có biểu đồ', 'Hãy chọn Tệp > Thống kê trước.')
        return
    fig.savefig('thongke.png', dpi=100)
    messagebox.showinfo('Đã lưu', 'Đã lưu ảnh thongke.png')


def cach_xep_loai():
    noi_dung = '\n'.join([
        'Giỏi: từ 8 trở lên',
        'Khá: từ 6.5 đến dưới 8',
        'Trung bình: từ 5 đến dưới 6.5',
        'Yếu: dưới 5',
    ])
    messagebox.showinfo('Cách xếp loại', noi_dung)


root = tk.Tk()
root.title('Thống kê điểm thi')

# Menu (mục d)
menubar = tk.Menu(root)
menu_tep = tk.Menu(menubar, tearoff=0)
menu_tep.add_command(label='Thống kê', command=thong_ke)
menu_tep.add_command(label='Lưu ảnh', command=luu_anh)
menu_tep.add_separator()
menu_tep.add_command(label='Thoát', command=root.destroy)
menubar.add_cascade(label='Tệp', menu=menu_tep)
menu_tg = tk.Menu(menubar, tearoff=0)
menu_tg.add_command(label='Cách xếp loại', command=cach_xep_loai)
menubar.add_cascade(label='Trợ giúp', menu=menu_tg)
root.config(menu=menubar)

# Khung nhập (mục a)
khung_nhap = tk.LabelFrame(root, text='Điểm thi (cách nhau bởi dấu phẩy)')
khung_nhap.pack(fill='x', padx=10, pady=10)
tk.Label(khung_nhap, text='Dãy điểm:').grid(row=0, column=0, padx=5, pady=5)
o_diem = tk.Entry(khung_nhap, width=60)
o_diem.grid(row=0, column=1, padx=5, pady=5)

# Biểu đồ nhúng (mục c)
khung_bd = tk.Frame(root)
khung_bd.pack(fill='both', expand=True, padx=10, pady=(0, 10))
fig = Figure(figsize=(6, 4.5), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=khung_bd)
canvas.get_tk_widget().pack(fill='both', expand=True)

root.mainloop()
```

#### Kiểm thử Câu 1

| Nhập | Mong đợi |
| --- | --- |
| 8.5, 7, 9, 4.5, 6, 7.5, 5.5, 8, 3, 6.5 | Giỏi 30%, Khá 30%, Trung bình 20%, Yếu 20%; tiêu đề ghi 10 sinh viên (khớp hình mẫu) |
| 8, 6.5, 5 | Ba lát 33%: 8 là Giỏi, 6.5 là Khá, 5 là Trung bình (thử đúng các mốc) |
| 4.99, 10 | Một lát Yếu, một lát Giỏi, mỗi lát 50% |
| 9, 10 | Chỉ một lát Giỏi 100%, ba loại còn lại bị bỏ |
| ô trống; 8, abc; 8, 11; 8, -1; 8,,7; 8, 7,; nan | Mỗi trường hợp một hộp lỗi, không vẽ gì |

Thử cả menu: chọn **Lưu ảnh** trước khi thống kê phải ra cảnh báo; sau khi thống kê thì file `thongke.png` xuất hiện cạnh file .py. Nhập dữ liệu khác rồi thống kê lại: hình cũ phải bị thay, không chồng lên. **Cách xếp loại** hiện đủ bốn mốc, **Thoát** đóng cửa sổ.

#### Lỗi thường gặp ở Câu 1

| Triệu chứng | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Có đường nét đứt ở đầu mỗi menu | Quên `tearoff=0` | Thêm vào `tk.Menu(...)` |
| Không thấy thanh menu | Quên `root.config(menu=menubar)` | Thêm dòng đó |
| Hộp lỗi hiện ngay khi mở chương trình | Viết `command=thong_ke()` | Bỏ ngoặc |
| `UnboundLocalError` ở `da_ve` | Gán `da_ve = True` trong hàm mà thiếu `global` | Khai báo `global da_ve` |
| Nhãn các lát đè lên nhau | Không lọc loại có 0 sinh viên | Lọc `dem[k] > 0` |
| Điểm 8 bị xếp vào Khá | Dùng `>` thay vì `>=` | Dùng `>=` tại các mốc |
| Biểu đồ không đổi sau khi thống kê | Quên `canvas.draw()` | Gọi sau khi vẽ |
| Hai lát màu giống nhau, màu đổi theo số loại | Không gán màu theo tên loại | Dùng dict `MAU` |

### Câu 2: Gửi file bằng TCP, cổng 65473 (5 điểm)

#### Bước 0: Hiểu bài toán

TCP là **dòng byte không có ranh giới**. Client gửi tiêu đề rồi gửi nội dung, nhưng server không có cách nào tự biết tiêu đề kết thúc ở đâu và nội dung kết thúc ở đâu. Vì vậy đề dùng quy ước **độ dài đi trước**:

```
client gửi:  ten_file|kich_thuoc\n   rồi   đúng kich_thuoc byte nội dung
server gửi:  OK\n
```

Dấu `\n` kết thúc dòng tiêu đề. Biết `kich_thuoc`, server nhận đúng từng đó byte rồi dừng. Cách khác là client đóng kết nối để báo hết file, nhưng khi đó server không còn kênh để trả `OK` về, nên đề chọn độ dài đi trước.

| Mục | Điểm | Bên | Việc phải làm |
| --- | --- | --- | --- |
| a | 1,25 | Client | Lấy đường dẫn từ `sys.argv[1]`, gửi tiêu đề, gửi nội dung từng khối 4096 byte, mở `rb` |
| b | 1,25 | Client | In tiến độ phần trăm sau mỗi khối, chờ và in Server: OK |
| c | 1,25 | Server | Đọc tiêu đề, nhận đủ byte bằng `recv(min(4096, con_lai))`, ghi vào `bai_nop/` bằng `wb`, gửi `OK\n`, rồi chờ client tiếp |
| d | 1,25 | Server | `os.path.basename`, bắt lỗi client ngắt giữa chừng và chạy tiếp |

#### Bước 1 (mục a): Client gửi tiêu đề và nội dung

```python
ten_file = os.path.basename(duong_dan)
kich_thuoc = os.path.getsize(duong_dan)

sock.sendall(f'{ten_file}|{kich_thuoc}\n'.encode('utf-8'))

with open(duong_dan, 'rb') as f:
    while True:
        khoi = f.read(4096)
        if not khoi:
            break
        sock.sendall(khoi)
```

- `'rb'` là đọc nhị phân: ảnh, video, file bất kỳ đều là byte. Mở bằng `'r'` sẽ cố giải mã thành chữ và làm hỏng file.
- `f.read(4096)` đọc tối đa 4096 byte rồi dừng, nên không nạp cả file vào bộ nhớ. Hết file thì trả `b''`.
- Kích thước lấy từ `os.path.getsize` (số **byte**), không phải số ký tự.

#### Bước 2 (mục b): Tiến độ và chờ xác nhận

```python
da_gui += len(khoi)
print(f'Đã gửi {da_gui * 100 // kich_thuoc}%')
...
tra_loi = sock.recv(1024).decode('utf-8').strip()
print('Server:', tra_loi)
```

Dùng phép chia nguyên `//` để ra 45% chứ không phải 45.60000000001%. Với file 200000 byte, khối đầu là 4096 byte, tức 2,048%, hiển thị 2%, đúng như hình mẫu của đề.

Không chia cho 0: file rỗng làm vòng lặp thoát ngay ở khối đầu, nên dòng in tiến độ không bao giờ chạy với `kich_thuoc = 0`.

#### Bước 3 (mục c): Server đọc tiêu đề và nhận đủ byte

**Đọc tiêu đề.** Nếu server gọi `recv(1024)` để lấy tiêu đề, nó có thể nhận luôn một phần nội dung file đứng ngay sau dấu xuống dòng, và phần đó bị lẫn vào. Cách đơn giản và đúng cho người mới: đọc **từng byte một** cho đến khi gặp `\n`. Tiêu đề chỉ vài chục byte nên không đáng kể về tốc độ.

```python
def doc_tieu_de(conn):
    du_lieu = b''
    while not du_lieu.endswith(b'\n'):
        byte = conn.recv(1)
        if byte == b'':
            raise ConnectionError('client ngắt')
        du_lieu += byte
        if len(du_lieu) > 1024:
            raise ValueError('tiêu đề quá dài')
    return du_lieu.decode('utf-8').strip()
```

`ConnectionError` là con của `OSError`, nên một khối `except OSError` ở ngoài sẽ bắt cả lỗi này lẫn lỗi mạng thật.

**Nhận đúng kích thước.** `recv(n)` chỉ hứa trả về **tối đa** n byte, có thể ít hơn. Vì vậy phải lặp và trừ dần số byte còn lại:

```python
con_lai = kich_thuoc
with open(duong_dan, 'wb') as f:
    while con_lai > 0:
        khoi = conn.recv(min(4096, con_lai))
        if khoi == b'':
            raise ConnectionError('client ngắt')
        f.write(khoi)
        con_lai -= len(khoi)
```

`min(4096, con_lai)` đảm bảo không đọc quá phần của file này. Trừ bằng `len(khoi)` (số byte thật nhận được), không trừ 4096. Mở `'wb'` vì ghi byte. Xong thì `conn.sendall(b'OK\n')`.

Tiêu đề tách bằng `rsplit('|', 1)`: cắt ở dấu `|` **cuối cùng**, nên tên file có chứa dấu `|` vẫn không làm hỏng việc lấy kích thước.

#### Bước 4 (mục d): Chặn ../ và sống sót khi client ngắt

- `os.path.basename('../../x.txt')` trả `'x.txt'`: bỏ phần đường dẫn, file luôn nằm trong `bai_nop/`. Client của ta đã tự gửi tên đã cắt, nhưng server **không được tin client**: một client viết tay có thể gửi tiêu đề độc hại. Nguyên tắc: dữ liệu đến từ ngoài luôn phải kiểm tra.
- Toàn bộ xử lý một client nằm trong `try/except/finally` **bên trong** vòng `while True`. Lỗi của một client chỉ kết thúc lượt của client đó; vòng lặp quay lại `accept()` chờ người tiếp theo.
- `finally: conn.close()` đảm bảo luôn đóng socket của client, dù thành công hay lỗi.
- Hạn chế cần biết: khi client ngắt giữa chừng, file dở dang vẫn nằm trong `bai_nop/`. Muốn gọn hơn có thể xóa nó trong nhánh lỗi, đề không yêu cầu.

#### Bước 5: Bản hoàn chỉnh

**msv\_ho\_ten\_server.py**

```python
import os
import socket

PORT = 65473
THU_MUC = 'bai_nop'


def doc_tieu_de(conn):
    du_lieu = b''
    while not du_lieu.endswith(b'\n'):
        byte = conn.recv(1)
        if byte == b'':
            raise ConnectionError('client ngắt')
        du_lieu += byte
        if len(du_lieu) > 1024:
            raise ValueError('tiêu đề quá dài')
    return du_lieu.decode('utf-8').strip()


os.makedirs(THU_MUC, exist_ok=True)

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(('0.0.0.0', PORT))
srv.listen()
print('Server nhận file đang chờ tại cổng', PORT, '...')

while True:
    conn, addr = srv.accept()
    print('Client mới:', addr)
    try:
        dong = doc_tieu_de(conn)
        ten_file, kich_thuoc = dong.rsplit('|', 1)
        kich_thuoc = int(kich_thuoc)
        ten_file = os.path.basename(ten_file)
        if ten_file == '' or kich_thuoc < 0:
            raise ValueError('tiêu đề không hợp lệ')

        print(f'Đang nhận {ten_file} ({kich_thuoc} byte)')
        duong_dan = THU_MUC + '/' + ten_file
        con_lai = kich_thuoc
        with open(duong_dan, 'wb') as f:
            while con_lai > 0:
                khoi = conn.recv(min(4096, con_lai))
                if khoi == b'':
                    raise ConnectionError('client ngắt')
                f.write(khoi)
                con_lai -= len(khoi)
        print('Đã lưu', duong_dan)
        conn.sendall(b'OK\n')
    except ValueError:
        print('Lỗi: tiêu đề không hợp lệ')
    except OSError:
        print('Lỗi: client ngắt kết nối giữa chừng')
    finally:
        conn.close()
```

Thứ tự `except` quan trọng: `ValueError` không thuộc họ `OSError` nên hai nhánh không giẫm nhau. Lưu ý `int('abc')` cũng ném `ValueError`, nên tiêu đề sai kích thước được bắt ở nhánh đầu.

**msv\_ho\_ten\_client.py**

```python
import os
import socket
import sys

PORT = 65473

if len(sys.argv) < 2:
    print('Cách dùng: python msv_ho_ten_client.py <đường_dẫn_file> [ip_server]')
    sys.exit()
duong_dan = sys.argv[1]
HOST = sys.argv[2] if len(sys.argv) > 2 else '127.0.0.1'

if not os.path.isfile(duong_dan):
    print('Không tìm thấy file:', duong_dan)
    sys.exit()

ten_file = os.path.basename(duong_dan)
kich_thuoc = os.path.getsize(duong_dan)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    sock.connect((HOST, PORT))
except ConnectionRefusedError:
    print('Không kết nối được tới server')
    sys.exit()

try:
    sock.sendall(f'{ten_file}|{kich_thuoc}\n'.encode('utf-8'))
    da_gui = 0
    with open(duong_dan, 'rb') as f:
        while True:
            khoi = f.read(4096)
            if not khoi:
                break
            sock.sendall(khoi)
            da_gui += len(khoi)
            print(f'Đã gửi {da_gui * 100 // kich_thuoc}%')
    tra_loi = sock.recv(1024).decode('utf-8').strip()
    if tra_loi:
        print('Server:', tra_loi)
    else:
        print('Server đóng kết nối mà không xác nhận')
except OSError:
    print('Mất kết nối với server')
finally:
    sock.close()
```

#### Kiểm thử Câu 2

Mở hai terminal trong cùng thư mục. Terminal 1 chạy `python msv_ho_ten_server.py`, thư mục `bai_nop` tự xuất hiện. Terminal 2 chạy `python msv_ho_ten_client.py anh.jpg`.

1. Tiến độ tăng dần tới 100% rồi in Server: OK; server in ba dòng Client mới, Đang nhận, Đã lưu.
2. So sánh file gốc với bản trong `bai_nop`: Windows dùng `fc /b anh.jpg bai_nop\anh.jpg`, Linux và macOS dùng `cmp anh.jpg bai_nop/anh.jpg`. Không in ra khác biệt nghĩa là giống từng byte.
3. Gửi tiếp một file thứ hai mà không tắt server: server vẫn chờ và nhận được.
4. Các kích thước biên: file rỗng, file nhỏ hơn 4096 byte, file đúng 4096 byte, file có tên tiếng Việt.
5. Client chạy sai: không truyền file (in hướng dẫn), file không tồn tại, server chưa bật (in Không kết nối được tới server).
6. **Ngắt giữa chừng:** tạm thêm `import time` và `time.sleep(0.01)` trong vòng gửi của client, gửi một file vài MB rồi nhấn Ctrl+C ở client. Server phải in Lỗi: client ngắt kết nối giữa chừng và vẫn nhận được client sau. Xong nhớ bỏ dòng sleep.
7. **Chặn ../:** tạm sửa client để gửi `ten_file = '../hack.txt'`. File phải nằm trong `bai_nop/hack.txt`, không được xuất hiện ở thư mục ngoài.

#### Lỗi thường gặp ở Câu 2

| Triệu chứng | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| File nhận về hỏng, hoặc kích thước lệch | Mở bằng `'r'`/`'w'`; hoặc tiêu đề và nội dung bị lẫn vào nhau | Dùng `'rb'`/`'wb'`; đọc tiêu đề từng byte |
| Server kẹt ở một file | Vòng nhận không trừ `con_lai` đúng, hoặc trừ 4096 thay vì `len(khoi)` | Trừ `len(khoi)` |
| Server sập khi client tắt | Không bọc nhận file trong `try/except` | Bọc trong vòng `while True`, không bọc ngoài |
| Client chờ mãi ở bước OK | Server quên `sendall(b'OK\n')` hoặc gửi chuỗi chưa `encode` | Gửi bytes: `b'OK\n'` |
| Tiến độ hiện số lẻ dài | Dùng `/` thay vì `//` | Dùng `da_gui * 100 // kich_thuoc` |
| Chạy lại server báo Address already in use | Cổng còn giữ từ lần trước | `SO_REUSEADDR` trước `bind` |
| Server chỉ nhận được một client | Quên vòng `while True` quanh `accept()` | Đặt `accept` trong vòng lặp |

## Phần B. Đề số 03

### Câu 1: Chuyển đổi nhiệt độ trong tuần (5 điểm)

#### Bước 0: Chia việc

| Mục | Điểm | Việc phải làm |
| --- | --- | --- |
| a | 1,25 | Label và Entry nhập 7 nhiệt độ; hai Radiobutton dùng chung một StringVar (mặc định °C → °F); Button có command; Label kết quả |
| b | 1,0 | Kiểm tra mọi giá trị là số và có đúng 7 giá trị |
| c | 1,25 | Đổi theo Radiobutton đang chọn, làm tròn 1 chữ số, hiển thị trung bình, cao nhất, thấp nhất kèm đơn vị |
| d | 1,5 | Biểu đồ đường nhúng, marker tròn, tiêu đề, nhãn trục y có đơn vị, bấm lại thì vẽ lại |

#### Bước 1 (mục a): Radiobutton và StringVar

Radiobutton là nhóm nút **chỉ chọn được một**, giống dãy nút chọn kênh trên radio đời cũ: bấm nút này thì nút kia bật ra. Chúng thuộc cùng một nhóm vì **dùng chung một biến**. Mỗi nút có `value` riêng; biến luôn giữ `value` của nút đang được chọn.

```python
chieu = tk.StringVar(value='C2F')

tk.Radiobutton(khung_nhap, text='°C → °F', variable=chieu, value='C2F').grid(row=1, column=1, sticky='w')
tk.Radiobutton(khung_nhap, text='°F → °C', variable=chieu, value='F2C').grid(row=1, column=2, sticky='w')
```

- `text` là chữ người dùng nhìn thấy, `value` là mã nội bộ. Dùng mã ngắn như `C2F`, `F2C` để khỏi gõ ký tự đặc biệt hai lần.
- `StringVar(value='C2F')` đặt luôn lựa chọn mặc định: nút nào có `value` trùng với biến sẽ được chọn sẵn.
- `StringVar` chỉ tạo được **sau** `root = tk.Tk()`.
- Đọc lựa chọn bằng `chieu.get()`, lúc bấm nút chứ không phải lúc dựng giao diện.

Bố cục `grid`: hàng 0 là Label và Entry (cho Entry `columnspan=2`), hàng 1 là Label Chiều đổi và hai Radiobutton, hàng 2 là Button, hàng 3 là Label kết quả. Button và Label kết quả cho `columnspan=3` để nằm giữa.

#### Bước 2 (mục b): Kiểm tra đúng 7 giá trị là số

Thứ tự kiểm tra hợp lý: ô trống, rồi đếm số phần, rồi từng phần có phải số hữu hạn không.

```python
cac_phan = chuoi.split(',')
if len(cac_phan) != 7:
    messagebox.showerror('Lỗi', f'Cần đúng 7 giá trị, bạn nhập {len(cac_phan)}')
    return None

for phan in cac_phan:
    try:
        x = float(phan.strip())
    except ValueError:
        messagebox.showerror('Lỗi', 'Giá trị không phải số: ' + repr(phan.strip()))
        return None
    if not math.isfinite(x):
        messagebox.showerror('Lỗi', 'Giá trị phải là số hữu hạn')
        return None
```

- Phải kiểm tra ô trống trước, vì `''.split(',')` trả về một phần tử rỗng và thông báo sẽ nói bạn nhập 1 giá trị, rất khó hiểu.
- `float('nan')` và `float('inf')` đều **hợp lệ**. Chúng lọt qua `try/except` rồi phá phép trung bình và biểu đồ, nên cần thêm `math.isfinite`.
- `1, 2, 3, 4, 5, 6, 7,` (thừa dấu phẩy cuối) cho 8 phần nên bị chặn ở bước đếm.

#### Bước 3 (mục c): Đổi, làm tròn, thống kê

```python
def c_sang_f(c):
    return c * 9 / 5 + 32

def f_sang_c(f):
    return (f - 32) * 5 / 9
```

Chú ý dấu ngoặc ở công thức thứ hai: `f - 32 * 5 / 9` là sai, vì phép nhân làm trước phép trừ. Python 3 luôn cho kết quả thực với `/`, nên `9 / 5` ra 1.8, không bị cắt thành 1.

Đổi từng giá trị rồi làm tròn bằng list comprehension:

```python
ket_qua = [round(c_sang_f(x), 1) for x in ds]
tb = sum(ket_qua) / len(ket_qua)
```

Định dạng bằng `:.1f` để 86 hiển thị là `86.0` như đề, không phải `86`. Với dữ liệu mẫu kết quả là 82.4, 86.0, 87.8, 91.4, 89.6, 84.2, 80.6; tổng là 602.0, chia 7 ra đúng 86.0.

Một lựa chọn cần nêu rõ: bài này thống kê trên các giá trị **đã làm tròn** (giá trị đang vẽ trên biểu đồ). Nếu tính trung bình trên giá trị chưa làm tròn rồi mới làm tròn, kết quả thỉnh thoảng lệch 0.1 ở chữ số cuối. Cả hai đều hợp lý; hãy chọn một cách và nhất quán.

#### Bước 4 (mục d): Biểu đồ đường, bấm lại thì vẽ lại

```python
ax.clear()
ax.plot(NGAY, ket_qua, marker='o')
ax.set_title(tieu_de)
ax.set_ylabel(f'Nhiệt độ ({don_vi})')
canvas.draw()
```

- `ax.plot(x, y, marker='o')` vẽ **một** đường nối các điểm, mỗi điểm có chấm tròn.
- `ax.clear()` là chỗ thỏa yêu cầu **xóa hình cũ**. Thiếu nó thì mỗi lần bấm lại thêm một đường mới chồng lên đường cũ, và nhãn trục có thể bị vẽ đè.
- `NGAY = ['T2', ..., 'CN']` có 7 nhãn **không trùng nhau**, nên truyền thẳng làm trục x là an toàn. Ở đề 01 tên người có thể trùng nên phải dùng `range(n)`; đây là khác biệt cần hiểu, không phải quy tắc thuộc lòng.
- Nhãn trục y và tiêu đề đổi theo chiều đổi, nên đặt `don_vi` và `tieu_de` trong hai nhánh `if / else`.

#### Bước 5: Bản hoàn chỉnh (MSV\_ho\_ten\_cau1.py)

```python
import math
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

NGAY = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']


def c_sang_f(c):
    return c * 9 / 5 + 32


def f_sang_c(f):
    return (f - 32) * 5 / 9


def doc_nhiet_do():
    # Trả về list 7 số hợp lệ, hoặc None nếu có lỗi (đã báo lỗi)
    chuoi = o_nhiet.get().strip()
    if chuoi == '':
        messagebox.showerror('Lỗi', 'Chưa nhập nhiệt độ')
        return None
    cac_phan = chuoi.split(',')
    if len(cac_phan) != 7:
        messagebox.showerror('Lỗi', f'Cần đúng 7 giá trị, bạn nhập {len(cac_phan)}')
        return None
    ds = []
    for phan in cac_phan:
        try:
            x = float(phan.strip())
        except ValueError:
            messagebox.showerror('Lỗi', 'Giá trị không phải số: ' + repr(phan.strip()))
            return None
        if not math.isfinite(x):
            messagebox.showerror('Lỗi', 'Giá trị phải là số hữu hạn')
            return None
        ds.append(x)
    return ds


def chuyen_doi():
    ds = doc_nhiet_do()
    if ds is None:
        return

    if chieu.get() == 'C2F':
        ket_qua = [round(c_sang_f(x), 1) for x in ds]
        don_vi = '°F'
        tieu_de = 'Nhiệt độ trong tuần (đổi C sang F)'
    else:
        ket_qua = [round(f_sang_c(x), 1) for x in ds]
        don_vi = '°C'
        tieu_de = 'Nhiệt độ trong tuần (đổi F sang C)'

    tb = sum(ket_qua) / len(ket_qua)
    nhan_kq.config(text=(f'Trung bình: {tb:.1f} {don_vi}; '
                         f'cao nhất: {max(ket_qua):.1f} {don_vi}; '
                         f'thấp nhất: {min(ket_qua):.1f} {don_vi}'))

    ax.clear()
    ax.plot(NGAY, ket_qua, marker='o')
    ax.set_title(tieu_de)
    ax.set_ylabel(f'Nhiệt độ ({don_vi})')
    canvas.draw()


root = tk.Tk()
root.title('Chuyển đổi nhiệt độ')
chieu = tk.StringVar(value='C2F')

khung_nhap = tk.LabelFrame(root, text='Dữ liệu')
khung_nhap.pack(fill='x', padx=10, pady=10)

tk.Label(khung_nhap, text='Nhiệt độ 7 ngày (T2 → CN):').grid(row=0, column=0, padx=5, pady=5, sticky='w')
o_nhiet = tk.Entry(khung_nhap, width=45)
o_nhiet.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

tk.Label(khung_nhap, text='Chiều đổi:').grid(row=1, column=0, padx=5, pady=5, sticky='w')
tk.Radiobutton(khung_nhap, text='°C → °F', variable=chieu, value='C2F').grid(row=1, column=1, sticky='w')
tk.Radiobutton(khung_nhap, text='°F → °C', variable=chieu, value='F2C').grid(row=1, column=2, sticky='w')

tk.Button(khung_nhap, text='Chuyển đổi', command=chuyen_doi).grid(row=2, column=0, columnspan=3, pady=5)
nhan_kq = tk.Label(khung_nhap, text='')
nhan_kq.grid(row=3, column=0, columnspan=3, pady=5)

khung_bd = tk.Frame(root)
khung_bd.pack(fill='both', expand=True, padx=10, pady=(0, 10))
fig = Figure(figsize=(6, 4), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=khung_bd)
canvas.get_tk_widget().pack(fill='both', expand=True)

root.mainloop()
```

#### Kiểm thử Câu 1

| Nhập và chiều đổi | Mong đợi |
| --- | --- |
| 28, 30, 31, 33, 32, 29, 27 với °C → °F | Trung bình: 86.0 °F; cao nhất: 91.4 °F; thấp nhất: 80.6 °F; trục y ghi Nhiệt độ (°F) |
| 32, 50, 68, 86, 104, 122, 212 với °F → °C | Các giá trị 0, 10, 20, 30, 40, 50, 100; Trung bình: 35.7 °C; cao nhất: 100.0 °C; thấp nhất: 0.0 °C |
| -40 lặp 7 lần, cả hai chiều | Luôn ra -40.0 (điểm mà hai thang trùng nhau) |
| Bấm lại sau khi đổi chiều | Hình cũ biến mất, tiêu đề và nhãn trục y đổi theo |
| 6 giá trị; 8 giá trị; thừa dấu phẩy cuối; abc; nan; inf; ô trống | Mỗi trường hợp một hộp lỗi, không vẽ gì |

#### Lỗi thường gặp ở Câu 1

| Triệu chứng | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Cả hai Radiobutton cùng sáng, hoặc không loại trừ nhau | Mỗi nút một biến riêng | Dùng chung một `StringVar` qua `variable=` |
| Không nút nào được chọn lúc mở | Quên đặt giá trị mặc định | `StringVar(value='C2F')` |
| `RuntimeError: Too early to create variable` | Tạo `StringVar` trước `tk.Tk()` | Tạo sau `root = tk.Tk()` |
| Kết quả đổi °F → °C sai | Viết `f - 32 * 5 / 9` | Có ngoặc: `(f - 32) * 5 / 9` |
| Hiện 86 thay vì 86.0 | Không định dạng | Dùng `:.1f` |
| Mỗi lần bấm thêm một đường chồng lên | Quên `ax.clear()` | Gọi trước khi vẽ |
| Nhãn trục y không đổi khi đổi chiều | Đặt nhãn cố định ngoài hàm | Đặt trong nhánh theo chiều đổi |
| Biểu đồ không cập nhật | Quên `canvas.draw()` | Gọi sau khi vẽ |

### Câu 2: Server nhận tin từ nhiều client, cổng 65475 (5 điểm)

#### Bước 0: Vì sao mỗi client cần một luồng

Hãy hình dung một quầy lễ tân. Nếu lễ tân đứng nghe một khách nói mãi (`recv()` chặn) thì không thể quay ra đón khách mới (`accept()` chặn). Ở đề 01 ta có hai việc chặn (`input` và `recv`); ở đây có **một việc chặn cho mỗi client, cộng thêm `accept`**. Lời giải: luồng chính chỉ đón khách, rồi giao từng khách cho một luồng riêng.

```
luồng chính:  accept() -> tạo luồng A -> accept() -> tạo luồng B -> accept() ...
luồng A:      recv() -> in -> recv() -> in -> ... -> đóng socket của A
luồng B:      recv() -> in -> recv() -> in -> ... -> đóng socket của B
```

| Mục | Điểm | Bên | Việc phải làm |
| --- | --- | --- | --- |
| a | 1,25 | Server | Tạo socket, bind, listen, lặp `accept()` trong `while True`, in Đã kết nối với (ip, port) |
| b | 1,25 | Server | Mỗi client một luồng daemon, in tin, xử lý thoát, đóng socket đúng client đó |
| c | 1,25 | Client | `connect` với HOST từ `sys.argv[1]`, bắt `ConnectionRefusedError` |
| d | 1,25 | Client | Vòng nhập: bỏ qua câu rỗng, q thoát, `sendall` UTF-8, báo mất kết nối |

#### Bước 1 (mục a): Vòng lặp đón client

```python
while True:
    conn, addr = srv.accept()
    print('Đã kết nối với', addr)
    # ... giao conn, addr cho một luồng
```

- `accept()` trả về `conn` (socket **riêng** của client này) và `addr` (tuple gồm IP và cổng của client). Socket `srv` vẫn nguyên để đón người sau.
- Hai client cùng IP vẫn phân biệt được nhờ **cổng khác nhau**, ví dụ `('127.0.0.1', 50630)` và `('127.0.0.1', 50644)`.
- Không có `while True` thì server chỉ đón được đúng một client rồi kết thúc.

#### Bước 2 (mục b): Luồng riêng cho từng client

```python
def xu_ly_client(conn, addr):
    try:
        while True:
            data = conn.recv(1024)
            if data == b'':
                break
            print(addr, ':', data.decode('utf-8', errors='replace'))
    except OSError:
        pass
    print(addr, 'đã thoát.')
    conn.close()

threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True).start()
```

- `target=xu_ly_client` **không có ngoặc**. Có ngoặc thì hàm chạy ngay trong luồng chính và server kẹt ở client đầu tiên.
- `args=(conn, addr)` là tuple truyền đối số **riêng cho luồng đó**. Mỗi luồng giữ cặp `conn, addr` của riêng mình.
- **Phản ví dụ kinh điển:** nếu bạn để `conn` là biến toàn cục rồi mọi luồng cùng đọc nó, thì khi client mới vào, `conn` bị gán lại và mọi luồng cùng đọc nhầm client mới nhất. Truyền qua `args` tránh hoàn toàn lỗi này.
- `b''` (client đóng bình thường) và `OSError` (bị cắt đột ngột) cùng dẫn tới một thông báo `đã thoát.`; sau đó `conn.close()` chỉ đóng socket của client này, các client khác không bị ảnh hưởng.
- `errors='replace'` để một byte hỏng không làm luồng này chết bất ngờ (và để socket không bị bỏ quên không đóng). Vì `recv(1024)` có thể cắt giữa một chữ có dấu, đây là bảo hiểm rẻ.
- `daemon=True` để khi tắt server, các luồng client không giữ chương trình lại.

#### Bước 3 (mục c): Client kết nối

```python
HOST = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'

try:
    sock.connect((HOST, PORT))
except ConnectionRefusedError:
    print('Không kết nối được tới server')
    sys.exit()
except OSError:
    print('Không kết nối được tới', HOST)
    sys.exit()
print('Đã kết nối. Gõ tin để gửi, gõ q để thoát')
```

Thứ tự `except` quan trọng. `ConnectionRefusedError` là con của `ConnectionError`, và `ConnectionError` là con của `OSError`. Nhánh **cụ thể hơn phải viết trước**; nếu đặt `except OSError` lên đầu thì nó nuốt luôn mọi trường hợp. Nhánh `OSError` thứ hai chỉ là phần thêm để sai IP hay hết thời gian chờ cũng không làm hiện traceback.

Server chưa chạy thì hệ điều hành từ chối kết nối ngay, đó chính là `ConnectionRefusedError`.

#### Bước 4 (mục d): Vòng nhập và gửi

```python
while True:
    try:
        msg = input()
    except (EOFError, KeyboardInterrupt):
        break
    if msg.strip() == '':
        continue
    if msg.strip() == 'q':
        break
    try:
        sock.sendall(msg.encode('utf-8'))
    except OSError:
        print('Mất kết nối với server')
        break

sock.close()
```

Một điều hay làm người mới ngạc nhiên: server tắt xong, tin gửi **ngay sau đó thường chưa báo lỗi**, và thông báo Mất kết nối chỉ hiện ở lần gửi **tiếp theo**. Lý do: lần gửi đầu chỉ đẩy dữ liệu vào bộ đệm của hệ điều hành; bên kia trả lời bằng tín hiệu từ chối, và chính tín hiệu đó làm lần gửi thứ hai lỗi. Vì đề quy định client **chỉ gửi, không nhận**, đây là cách phát hiện đúng với yêu cầu. Khi chấm hay thử, đừng nghĩ là code sai.

#### Bước 5: Bản hoàn chỉnh

**msv\_ho\_ten\_server.py**

```python
import socket
import threading

PORT = 65475


def xu_ly_client(conn, addr):
    try:
        while True:
            data = conn.recv(1024)
            if data == b'':
                break
            print(addr, ':', data.decode('utf-8', errors='replace'))
    except OSError:
        pass
    print(addr, 'đã thoát.')
    conn.close()


srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(('0.0.0.0', PORT))
srv.listen()
print('Server đang chờ client ở cổng', PORT)

try:
    while True:
        conn, addr = srv.accept()
        print('Đã kết nối với', addr)
        threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True).start()
except KeyboardInterrupt:
    print('Server dừng.')
finally:
    srv.close()
```

**msv\_ho\_ten\_client.py**

```python
import socket
import sys

PORT = 65475
HOST = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    sock.connect((HOST, PORT))
except ConnectionRefusedError:
    print('Không kết nối được tới server')
    sys.exit()
except OSError:
    print('Không kết nối được tới', HOST)
    sys.exit()
print('Đã kết nối. Gõ tin để gửi, gõ q để thoát')

while True:
    try:
        msg = input()
    except (EOFError, KeyboardInterrupt):
        break
    if msg.strip() == '':
        continue
    if msg.strip() == 'q':
        break
    try:
        sock.sendall(msg.encode('utf-8'))
    except OSError:
        print('Mất kết nối với server')
        break

sock.close()
```

#### Kiểm thử Câu 2

Mở 4 terminal: một cho server, ba cho client.

1. Chạy server trước, rồi chạy ba client. Server in ba dòng Đã kết nối với, mỗi dòng một cổng khác nhau.
2. Gõ xen kẽ giữa ba client. Server phải in tin của cả ba, đúng thứ tự gõ, không client nào chặn client khác.
3. Gõ `Xin chào, tôi là Việt`: chữ có dấu phải hiển thị đúng trên server.
4. Nhấn Enter khi chưa gõ gì: server không in gì.
5. Một client gõ `q`: server in (ip, port) đã thoát. và hai client còn lại vẫn gửi bình thường.
6. Đóng cả cửa sổ terminal của một client: server vẫn in đúng một dòng đã thoát, không có traceback.
7. Chạy client khi chưa bật server: in Không kết nối được tới server rồi kết thúc, không có lỗi dài.
8. Tắt server bằng Ctrl+C khi client đang nối, rồi gõ hai tin ở client: lần gõ thứ hai in Mất kết nối với server và client kết thúc.
9. Bật lại server ngay lập tức: không bị Address already in use.
10. Thử qua hai máy: `python msv_ho_ten_client.py <IP máy server>`; có thể phải cho phép Python qua tường lửa của máy server.

#### Lỗi thường gặp ở Câu 2

| Triệu chứng | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Chỉ client đầu tiên gửi được, client sau treo | Xử lý `recv` ngay trong vòng `accept`, không có luồng | Giao mỗi client cho một luồng |
| Tin của nhiều client đều hiện cùng một (ip, port) | Dùng `conn`, `addr` toàn cục thay vì truyền qua `args` | `args=(conn, addr)` |
| Server đứng im ở client đầu | Viết `target=xu_ly_client(conn, addr)` có ngoặc | Bỏ ngoặc |
| Server in lỗi dài khi client tắt đột ngột | `recv` không nằm trong `try/except OSError` | Bọc `recv` |
| Socket của client không được đóng | Luồng chết vì lỗi giải mã, không tới `conn.close()` | `errors='replace'` và `try/finally` |
| Client chưa báo mất kết nối ngay khi server tắt | Lần gửi đầu chỉ vào bộ đệm | Bình thường, báo ở lần gửi thứ hai |
| Ctrl+C không dừng được server trên Windows | `accept()` đang chặn nên chưa nhận tín hiệu | Dùng Ctrl+Break, đóng cửa sổ, hoặc nối thêm một client để đánh thức |
| `Address already in use` | Cổng còn giữ từ lần chạy trước | `SO_REUSEADDR` trước `bind` |
| Chữ có dấu thành ký tự lạ trong terminal Windows | Terminal không dùng UTF-8 | `chcp 65001` hoặc Windows Terminal |

## Đối chiếu thang điểm

| Đề | Mục | Điểm | Chỗ trong bài giải |
| --- | --- | --- | --- |
| 02 | 1a | 0,75 | Bước 1: Label, Entry |
| 02 | 1b | 1,0 | Bước 3: kiểm tra dãy, tách và đổi kiểu |
| 02 | 1c | 2,0 | Bước 4 và 5: đếm đúng mốc, biểu đồ tròn nhúng, bỏ loại trống, tiêu đề tổng |
| 02 | 1d | 1,25 | Bước 2 và 6: menu Tệp, Trợ giúp, lưu ảnh, hộp thoại |
| 02 | 2a | 1,25 | Bước 1: mở file `rb`, khối 4096 byte |
| 02 | 2b | 1,25 | Bước 2: tiến độ phần trăm và Server: OK |
| 02 | 2c | 1,25 | Bước 3: tiêu đề, nhận đủ byte, `wb`, gửi OK |
| 02 | 2d | 1,25 | Bước 4: `basename`, bắt lỗi ngắt, chạy tiếp |
| 03 | 1a | 1,25 | Bước 1: Radiobutton dùng chung StringVar |
| 03 | 1b | 1,0 | Bước 2: đúng 7 giá trị, đều là số |
| 03 | 1c | 1,25 | Bước 3: đổi, làm tròn, trung bình, cao nhất, thấp nhất |
| 03 | 1d | 1,5 | Bước 4: biểu đồ đường, marker tròn, vẽ lại |
| 03 | 2a | 1,25 | Bước 1: vòng `accept` |
| 03 | 2b | 1,25 | Bước 2: luồng riêng cho từng client |
| 03 | 2c | 1,25 | Bước 3: kết nối, `ConnectionRefusedError` |
| 03 | 2d | 1,25 | Bước 4: vòng nhập, gửi, mất kết nối |

## Ba đề nhìn cùng nhau

Nắm khung chung thì đề lạ nào cũng quen: câu 1 luôn là đọc, kiểm tra, tính, cập nhật biểu đồ; câu 2 luôn là xử lý các lời gọi chặn.

|  | Đề 01 | Đề 02 | Đề 03 |
| --- | --- | --- | --- |
| Biểu đồ Câu 1 | Cột, `bar_label` | Tròn, `autopct` | Đường, `marker='o'` |
| Widget mới | Entry, Button | Menu (không Button) | Radiobutton, StringVar |
| Câu 2 | Chat 1-1, hai luồng | Gửi file, độ dài đi trước | Nhiều client, mỗi client một luồng |
| Ý mạng cốt lõi | `input` và `recv` cùng chặn | TCP là dòng byte, phải nhận đủ n byte | `accept` và `recv` cùng chặn |

## Checklist trước khi nộp

- Tên file đúng theo đề và thay msv, ho\_ten bằng thông tin thật; mỗi đề trong một thư mục.
- Câu 1: chạy được từ đầu, thử dữ liệu mẫu của đề cho ra đúng hình mẫu, thử ít nhất ba kiểu nhập sai.
- Câu 2: chạy server trước, client sau trên 127.0.0.1; thử các tình huống thoát bình thường, đóng đột ngột và server chưa chạy.
- Không có traceback khi dùng bình thường, không còn dòng debug thừa.
- Bạn giải thích được từng dòng mình nộp, đặc biệt: vì sao `command` không có ngoặc, vì sao cần `canvas.draw()`, vì sao `recv` có thể trả về ít byte hơn yêu cầu, vì sao mỗi client cần một luồng.
