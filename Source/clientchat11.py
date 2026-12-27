import socket

HOST = '127.0.0.1'  
PORT = 60002

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f'Da ket noi toi server {HOST}:{PORT}')
        #nhap ten
        my_name = input('Nhap ten cua ban: ')
        s.sendall(my_name.encode('utf-8'))

        #vong lap gui va nhan
        while True:
            #gui
            packet = input('Ban: ')
            try:
                s.sendall(packet.encode('utf-8'))
            except OSError:
                print('Loi gui tin, mat ket noi voi server.')
                break

            #nhan tu server
            print('Dang cho server tra loi...')
            try:
                data = s.recv(1024)
                if not data:
                    print('Server da ngat ket noi.')
                    break
                msg = data.decode('utf-8')
                print(f'Server: {msg}')
            except OSError:
                print('Mat ket noi voi server.')
                break
if __name__ == '__main__':
    main()
