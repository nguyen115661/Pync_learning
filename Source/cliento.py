import socket
import threading

HOST = '172.26.6.50'   # địa chỉ IP của server (127.0.0.1 = chính máy này)
PORT = 65438         # cổng server đang lắng nghe


def nhan_tin(s):
    '''Chạy trong luồng phụ: liên tục nhận tin từ server và in ra.'''
    while True:
        try:
            data = s.recv(1024)              # chờ tối đa 1024 byte
            if not data:                     # b'' = server đã đóng kết nối
                print('\nServer da dong ket noi.')
                break
            print('\n' + data.decode('utf-8'))
        except OSError:                      # socket đã bị đóng (do mình thoát)
            break


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print('Da ket noi\n')

        #name = input('Nhap ten cua ban: ')
        name = "ToanPCDaDenDay"
        while True:
            s.sendall(name.encode('utf-8'))      # gửi tên cho server

        # Tạo và khởi động luồng nhận tin
        t = threading.Thread(target=nhan_tin, args=(s,), daemon=True)
        t.start()

        # Luồng chính: đọc bàn phím và gửi đi
        while True:
            packet = input()
            if packet.lower() == 'exit':
                break
            s.sendall(packet.encode('utf-8'))


if __name__ == '__main__':
    main()