"""
udp与tcp不同，udp是面向无连接的，因此不能使用accept、send、recv等方法，与tcp的代码有所区别
"""
import socket


class UdpServer:
    def __init__(self):
        udp_server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.address = ('localhost', 8000)
        udp_server.bind(self.address)
        self.udp_server = udp_server

    def handle_data(self, recv_data, ip_port):
        print(f'客户端{ip_port}发送过来的数据：{recv_data.decode()}')
        send_content = input('请输入要发送的数据：')
        self.udp_server.sendto(send_content.encode(), ip_port)  # 发送数据集到相应的客户端里
        print("数据发送成功！")
        if send_content == 'exit':
            return send_content

    def accept_connect(self):
        print("成功启动服务器，正在等待客户端的连接……")
        while True:
            recv_data, ip_port = self.udp_server.recvfrom(1024)
            send_content = self.handle_data(recv_data, ip_port)
            if send_content == 'exit':
                print('服务端关闭了连接')
                break

    def __del__(self):
        self.udp_server.close()  # 关闭套接字对象


if __name__ == '__main__':
    server = UdpServer()
    server.accept_connect()

