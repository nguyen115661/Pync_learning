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
