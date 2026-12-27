import socket
import threading

HOST = '0.0.0.0'
PORT = 60002


def xu_ly_client(conn, addr):
    name = None
    try:
        name = conn.recv(1024).decode('utf-8').strip() or str(addr)
        print(f'{name} {addr} da ket noi')

        while True:
            data = conn.recv(1024)
            if not data:                 #client thoat
                break
            msg = data.decode('utf-8')
            print(f'{name}: {msg}')
    except OSError: #ngat ket noi
        pass                         
    finally:
        conn.close()
        if name:
            print(f'<-- {name} da ngat ket noi')


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f'Server dang cho tai {HOST}:{PORT}')

        while True:
            conn, addr = s.accept()
            threading.Thread(target=xu_ly_client, args=(conn, addr),daemon=True).start()


if __name__ == '__main__':
    main()
