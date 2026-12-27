import socket
import threading

PORT = 65432
HOST = '0.0.0.0'
da_thoat = threading.Event()

def nhan(conn):
    try:
        while True:
            data = conn.recv(1024)
            if data == b'':
                break
            print('Bạn kia:', data.decode('utf-8'))
    except OSError:
        pass
    if not da_thoat.is_set():
        print('Bạn kia đã thoát. Gõ q để kết thúc.')

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind((HOST, PORT))
srv.listen()
print('Server đang chờ client ở cổng', PORT)

conn, addr = srv.accept()
print('Đã kết nối với', addr, '- gõ q để thoát')

threading.Thread(target=nhan, args=(conn,), daemon=True).start()

while True:
    try:
        msg = input()
    except (EOFError, KeyboardInterrupt):
        break
    if msg.strip() == 'q':
        break
    if msg.strip() == '':
        continue
    try:
        conn.sendall(msg.encode('utf-8'))
    except OSError:
        pass

da_thoat.set()
conn.close()
srv.close()
