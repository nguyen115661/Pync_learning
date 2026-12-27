import socket
import threading

HOST = '127.0.0.1'
PORT = 60002

def nhan_tin(s):
    '''Luồng phụ: liên tục lắng nghe và in tin nhắn từ Server.'''
    while True:
        try:
            data = s.recv(1024)
        except OSError:
            break
        if not data:
            print('\nServer da ngat ket noi. Nhan Enter de thoat.')
            break
        msg = data.decode('utf-8')
        print(f'\nServer: {msg}')

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f'Da ket noi toi server {HOST}:{PORT}')
        #gui ten
        name = input('Nhap ten cua ban: ')
        s.sendall(name.encode('utf-8'))

        # luong nhan
        t = threading.Thread(target=nhan_tin, args=(s,), daemon=True)
        t.start()
        #luong gui
        while True:
            packet = input()
            try:
                s.sendall(packet.encode('utf-8'))
            except OSError:
                print('Mat ket noi voi server.')
                break

if __name__ == '__main__':
    main()
