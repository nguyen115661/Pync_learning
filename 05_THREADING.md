# Chương 6. Threading trong lập trình mạng

Nếu bạn đã làm bài tập 3 cuối Chương 5, bạn sẽ thấy ngay một vấn đề: **khi Server đang bận nói chuyện với Client 1, Client 2 gõ cửa không ai thèm nghe!**

Và trong bài **Chat 1-1** (Đề 01), nếu bạn không dùng luồng phụ, bạn phải **gõ 1 câu rồi đứng im chờ bạn kia trả lời** — không thể gõ liên tiếp 2 câu được! **Threading** (*đa luồng*) sinh ra để giải quyết đúng hai bài toán này.

---

## 6.1. Luồng (*Thread*) là gì?

- **Tiến trình** (*process*): là một chương trình Python đang chạy.
- **Luồng** (*thread*): là **một "nhân viên" chạy việc độc lập bên trong cùng chương trình đó**.
- Mặc định, mỗi chương trình Python chỉ có **1 nhân viên duy nhất**, gọi là **luồng chính** (*main thread*).
- Khi bạn gọi `threading.Thread(...)` rồi `.start()`, Python tuyển thêm một **luồng phụ** (*worker thread*) làm một việc khác **đồng thời** (*song song*) với luồng chính!

---

## 6.2. Tại sao KHÔNG THỂ chỉ dùng 1 luồng trong lập trình mạng?

Có 3 hàm trong Python là **hàm chặn** (*blocking call* — chương trình phải đứng yên chờ nó xong mới chạy xuống dòng dưới):
1. `input()` — đứng chờ bạn gõ phím Enter.
2. `conn.recv(4096)` — đứng chờ bên kia gửi dữ liệu tới.
3. `server.accept()` — đứng chờ một Client mới kết nối.

### Tình huống A — Chat 1-1 nói tự do (Đề 01 Câu 2)
Nếu chỉ có 1 luồng chạy tuần tự:
```python
while True:
    msg = input()            # <-- Bị KẸT ở đây chờ bạn gõ! Tin bạn kia gửi tới KHÔNG hiện lên được!
    sock.sendall(msg.encode("utf-8"))
    data = sock.recv(4096)   # <-- Bị KẸT ở đây chờ bạn kia trả lời! Bạn KHÔNG gõ tiếp câu 2 được!
    print("Bạn kia:", data.decode("utf-8"))
```
**Giải pháp 2 luồng cho mỗi bên:**
- **Luồng chính**: chỉ lo `while True: input()` → gửi tin đi.
- **Luồng phụ (`daemon=True`)**: chỉ lo `while True: recv()` → in `"Bạn kia: <nội dung>"`.

### Tình huống B — Server phục vụ nhiều Client (Đề 03 Câu 2)
Nếu chỉ có 1 luồng:
```python
while True:
    conn, addr = server.accept()  # Đón Client 1
    while True:
        data = conn.recv(4096)    # <-- Bị KẸT mãi ở Client 1!
        ...                       #     Client 2, 3 KHÔNG BAO GIỜ được accept()!
```
**Giải pháp mỗi Client một luồng riêng:**
- **Luồng chính (lễ tân)**: chỉ lo `while True: conn, addr = server.accept()`, đón xong giao ngay cho 1 nhân viên mới rồi quay lại cửa đón tiếp Client 2, 3, 4...
- **Mỗi luồng phụ (`daemon=True`)**: chăm sóc riêng 1 Client `(conn, addr)` từ lúc vào đến lúc thoát!

```mermaid
flowchart LR
    M["Luồng chính Server<br/>while True: accept()"] -->|"Giao Client 1"| T1["Luồng phụ 1<br/>recv() từ Client 1"]
    M -->|"Giao Client 2"| T2["Luồng phụ 2<br/>recv() từ Client 2"]
    M -->|"Giao Client 3"| T3["Luồng phụ 3<br/>recv() từ Client 3"]
```

---

## 6.3. Cú pháp `threading.Thread` và ý nghĩa từng tham số

```python
import threading

t = threading.Thread(
    target=ten_ham,       # Tên hàm luồng phụ sẽ chạy (KHÔNG CÓ dấu ()!)
    args=(conn, addr),    # Tuple các tham số truyền vào hàm đó
    daemon=True           # Luồng nền: tự tắt theo khi luồng chính kết thúc!
)
t.start()                 # Bắt đầu chạy luồng phụ (phải gọi .start() mới chạy!)
```

### Giải thích 4 điểm CỰC DỄ NHẦM:
1. **`target=ten_ham`** (KHÔNG có `()`): giống hệt `command=` trong Tkinter! Nếu bạn viết `target=xu_ly(conn, addr)`, hàm `xu_ly` sẽ chạy ngay trên **luồng chính** và làm treo chương trình.
2. **`args=(conn,)`** — **dấu phẩy bắt buộc** khi chỉ có 1 tham số!
   - `(conn)` trong Python chỉ là `conn` trong dấu ngoặc thường, KHÔNG phải tuple → lỗi `TypeError`.
   - `(conn,)` mới là tuple có 1 phần tử → ĐÚNG!
   - Với 2 tham số `(conn, addr)` thì đã có dấu phẩy rồi.
3. **`daemon=True`** (*luồng nền / luồng ma*):
   - Khi luồng chính kết thúc (ví dụ bạn gõ `q` thoát Chat hoặc nhấn `Ctrl+C` tắt Server), **tất cả luồng phụ `daemon=True` tự động kết thúc theo**, chương trình thoát sạch sẽ không bị treo cứng ở terminal!
   - Nếu để `daemon=False` (mặc định), khi bạn gõ `q` thoát, chương trình vẫn không chịu tắt nếu luồng phụ còn kẹt ở `recv()`!
4. **`t.start()` vs `t.join()`**:
   - `t.start()`: khởi động luồng phụ rồi **trả về ngay** để luồng chính làm việc khác.
   - `t.join()`: bắt luồng hiện tại **đứng chờ** cho đến khi luồng `t` chạy xong hẳn. (Trong Server multi-client và Chat có `daemon=True`, ta thường **không gọi `join()`** vì luồng chính còn phải chạy `accept()` hoặc `input()`!)

---

## 6.4. Ví dụ 1: Thread đơn giản (quan sát 2 việc chạy song song)

```python
import threading
import time

def cong_viec_phu(ten, so_lan):
    for i in range(1, so_lan + 1):
        print(f"  [Luồng phụ - {ten}] Bước {i}")
        time.sleep(0.5)

t = threading.Thread(target=cong_viec_phu, args=("Tải file", 4), daemon=True)
t.start()

# Luồng chính vẫn chạy song song ngay lập tức!
for j in range(1, 5):
    print(f"[Luồng chính] Xử lý việc {j}")
    time.sleep(0.3)

t.join()  # Đợi luồng phụ làm nốt trước khi kết thúc chương trình
print("Hoàn tất cả hai!")
```

---

## 6.5. Ví dụ 2: Server phục vụ nhiều Client đồng thời

Đây chính là mô hình cốt lõi của **Đề 03 Câu 2** (đổi sang cổng thử nghiệm `50001` để không đụng đề thi).

```python
import socket
import threading

HOST = "0.0.0.0"
PORT = 50001

def xu_ly_client(conn, addr):
    print(f"Đã kết nối với {addr}")
    try:
        while True:
            data = conn.recv(4096)
            if not data:  # Client đóng kết nối bình thường
                break
            print(f"{addr} : {data.decode('utf-8')}")
    except OSError:
        pass
    finally:
        print(f"{addr} đã thoát.")
        conn.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()
print(f"Server multi-client đang chờ tại cổng {PORT}...")

try:
    while True:
        conn, addr = server.accept()
        t = threading.Thread(target=xu_ly_client, args=(conn, addr), daemon=True)
        t.start()
except KeyboardInterrupt:
    print("\nĐã tắt server.")
finally:
    server.close()
```

**Điểm đáng chú ý:**
- Nếu 1 Client rút dây hoặc gõ `q`, chỉ **luồng phụ của riêng Client đó** rơi vào `finally` và gọi `conn.close()`. Luồng chính và tất cả các Client khác **vẫn chạy hoàn toàn bình thường**!

---

## 6.6. Ví dụ 3: Chat hai chiều (tư duy dùng cho Đề 01 Câu 2)

Một mẹo tinh tế trong bài Chat 2 chiều: **khi chính BẠN gõ `q` và đóng socket**, luồng phụ của bạn đang kẹt trong `sock.recv(4096)` sẽ lập tức bị ném `OSError`! Nếu không có biến cờ báo hiệu "chính mình tự thoát", luồng phụ sẽ in nhầm câu `"Bạn kia đã thoát. Gõ q để kết thúc."`!

Ta giải quyết gọn gàng bằng một đối tượng **`threading.Event()`** (một chiếc cờ an toàn giữa các luồng):
- Ban đầu cờ chưa bật (`tu_thoat.is_set()` là `False`).
- Khi bạn gõ `q`: bật cờ `tu_thoat.set()`, rồi mới `sock.close()`.
- Trong luồng nhận, khi gặp `b""` hoặc `OSError`: **kiểm tra `if not tu_thoat.is_set():`** thì mới in `"Bạn kia đã thoát. Gõ q để kết thúc."`!

```python
import socket
import threading

def chay_chat(conn):
    tu_thoat = threading.Event()  # Cờ báo hiệu chính mình chủ động gõ q

    def nhan_tin():
        while True:
            try:
                data = conn.recv(4096)
                if not data:
                    if not tu_thoat.is_set():
                        print("\nBạn kia đã thoát. Gõ q để kết thúc.")
                    break
                print(f"\nBạn kia: {data.decode('utf-8')}")
            except OSError:
                if not tu_thoat.is_set():
                    print("\nBạn kia đã thoát. Gõ q để kết thúc.")
                break

    t = threading.Thread(target=nhan_tin, daemon=True)
    t.start()

    # Luồng chính chỉ lo input() và gửi
    while True:
        try:
            msg = input()
        except EOFError:
            msg = "q"
        if msg == "q":
            tu_thoat.set()
            break
        if not msg.strip():
            continue
        try:
            conn.sendall(msg.encode("utf-8"))
        except OSError:
            print("Kết nối đã bị đóng. Đang thoát...")
            break

    conn.close()
```
*(Ở [07_SIX_EXERCISES_SOLUTIONS.md](./07_SIX_EXERCISES_SOLUTIONS.md), hàm này sẽ được tách rõ thành 2 file `hoi_thoai_server.py` và `hoi_thoai_client.py` hoàn chỉnh, chạy độc lập!)*

---

## 6.7. Lỗi thường gặp với Threading

| Lỗi | Nguyên nhân | Cách sửa |
| --- | --- | --- |
| Chương trình bị kẹt, không đón Client thứ 2 | Viết `target=xu_ly_client(conn, addr)` (có dấu `()`!) | Bỏ `()`, dùng `target=xu_ly_client, args=(conn, addr)` |
| `TypeError: ... argument after * must be an iterable` | Viết `args=(conn)` thiếu dấu phẩy | Viết `args=(conn,)` |
| Gọi `t = Thread(...)` mà luồng không chạy | Quên gọi `t.start()` | Luôn gọi `t.start()` |
| Gõ `q` thoát rồi nhưng terminal vẫn treo không về dấu nhắc | Quên `daemon=True` | Thêm `daemon=True` vào `Thread(...)` |
| Khi tự gõ `q` vẫn hiện `"Bạn kia đã thoát"` | Đóng socket khi luồng nhận chưa biết là mình tự thoát | Dùng cờ `tu_thoat = threading.Event()` |

---

## 6.8. Bài tập nhỏ tự luyện

1. Viết chương trình có 2 luồng phụ: luồng 1 đếm số từ `1` đến `5` (cách nhau 0,3 giây), luồng 2 in các chữ cái `A` đến `E` (cách nhau 0,5 giây). Dùng `join()` để đợi cả hai in xong rồi in `"Xong!"`.
2. Ở Ví dụ 2, mở 1 terminal chạy server và 2 terminal chạy client (có thể dùng `demo_client.py` hoặc viết client gửi tin 1 chiều). Cho Client 1 thoát, xác nhận Client 2 vẫn gửi được tin bình thường!

Tiếp theo: chinh phục dạng bài tinh tế nhất trong 3 đề — Truyền file qua TCP ở [06_FILE_TRANSFER.md](./06_FILE_TRANSFER.md)!
