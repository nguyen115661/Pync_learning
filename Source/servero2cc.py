import socket
import threading

HOST = '0.0.0.0'     # lắng nghe trên mọi card mạng
PORT = 60003


def nhan_tin(conn, name):
    while True:
        try:
            data = conn.recv(1024)
        except OSError:
            break
        if not data:
            print(f'\n{name} da ngat ket noi.')
            break
        msg = data.decode('utf-8')
        print(f'\n{name}: {msg}')


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()  
        print(f'Server dang cho tai {HOST}:{PORT}')

        conn, addr = s.accept()              # chờ tới khi có client kết nối
        print('Da ket noi thanh cong', addr)

        with conn:
            name = conn.recv(1024).decode('utf-8')
            print('Ten nguoi client la:', name)

            t = threading.Thread(target=nhan_tin, args=(conn, name), daemon=True)
            t.start()

            while True:                      # luồng chính: gõ và gửi
                packet = input()
                try:
                    conn.sendall(packet.encode('utf-8'))
                except OSError:              # client đã thoát
                    break


if __name__ == '__main__':
    main()