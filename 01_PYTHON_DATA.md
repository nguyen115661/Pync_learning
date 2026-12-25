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
