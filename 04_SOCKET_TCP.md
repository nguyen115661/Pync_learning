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
