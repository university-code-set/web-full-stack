import socket
import threading


def handle(new_client):
    # 对客户端发送过来的数据进行解码
    recv_data = new_client.recv(1024).decode('utf-8')
    if recv_data:
        print("客户端发送的数据为:", recv_data)

        # 向客户端返回响应
        send_data = "我已经接收到客户端发送的数据".encode('utf-8')
        new_client.send(send_data)
    else:
        # 与客户端终止连接
        new_client.close()
        print("客户端已关闭")


if __name__ == '__main__':
    # 创建服务端套接字对象
    sever = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 绑定端口号
    sever.bind(('', 9090))

    # 设置最大监听数
    sever.listen(128)

    # 设置端口号复用
    sever.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    while True:
        # 等待客户端发送的请求
        new_client, ip_port = sever.accept()
        t = threading.Thread(target=handle, args=(new_client,), daemon=True)
        t.start()




