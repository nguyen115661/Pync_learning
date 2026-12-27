import socket
import threading
import sys

PORT = 65432
HOST = '127.0.0.1'

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

thoat = threading.Event()

def nhan(conn):
    try:
        while True:
            data = conn.recv(1024)
            mess = data.decode("utf-8")
            if data == b'':
                break
            print(f'{mess}')
    except OSError:
        pass
    print('Server da tat.') 

try:
    sock.connect((HOST, PORT))
except OSError:
    print('Khong ket noi duoc toi', HOST)
    sys.exit()
print(f'Da ket noi toi server: {HOST}')
threading.Thread(target=nhan, args=(conn,), deamon=True).start()

while True:
    try:
        msg = input("Nhap tin nhan: ")
    except (OSError, KeyboardInterrupt):
        break
    try:
        sock.sendall(msg.encode('utf-8'))
    except OSError:
        pass
    
thoat.set()
sock.close()

#Meomeoo
