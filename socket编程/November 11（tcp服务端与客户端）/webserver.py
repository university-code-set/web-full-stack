import socket
import threading
import sys


class HttpWebServer(object):
    """静态web服务器"""
    def __init__(self, port):
        # 创建套接字对象
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # 绑定端口号
        server.bind(("localhost", port))
        # 设置最大监听数
        server.listen(128)
        # 设置端口号复用
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
        self.web_server = server

    @staticmethod
    def handle_client_data(new_client, ip_port):
        """处理客户端对服务器发送的请求"""
        print(f"客户端的ip和端口号为：{ip_port}")
        # 接收客户端发送的请求
        client_data = new_client.recv(4096).decode('utf-8')
        if client_data == 0:
            print("关闭了浏览器")
            new_client.close()
            return
        request_path = client_data.split(' ', maxsplit=2)[1]  # 获取用户输入的资源路径
        # 判断请求是否为根目录，是则返回首页数据
        if request_path == '/':
            request_path = 'static/index.html'
        else:
            request_path = request_path[1:]
        print(request_path)
        try:
            # 打开用户指定的资源
            with open(request_path, 'rb') as f:
                file_data = f.read()
        except FileNotFoundError:
            # 请求资源不存在，返回错误信息
            # 响应行
            response_line = 'HTTP/1.1 404 NotFound\r\n'
            # 响应头
            response_header = 'Server:PWS1.0\r\n'

            with open('static/error.html', 'rb') as f:
                file_data = f.read()

            # 响应体
            response_body = file_data
            # 拼接响应报文
            response_data = (response_line + response_header + '\r\n').encode('utf-8') + response_body
            # 发送数据
            new_client.send(response_data)
        else:
            # 请求资源存在，返回指定数据
            # 响应行
            response_line = "HTTP/1.1 200 OK\r\n"
            # 响应头
            response_header = "Server:PWS1.0\r\n"
            # 响应体
            response_body = file_data
            # 拼接响应报文
            response_data = (response_line + response_header + "\r\n").encode("utf-8") + response_body

            # 发送数据
            new_client.send(response_data)
        finally:
            # 关闭客户端套接字
            new_client.close()

    def accept_listen(self):
        while True:
            # 多任务处理客户端的请求
            new_client, port = self.web_server.accept()
            handle_thread = threading.Thread(target=self.handle_client_data, args=(new_client, port), daemon=True)
            handle_thread.start()


def start_server():
    try:
        # 判断是否在终端中启动服务器
        port = int(sys.argv[1])  # 获取cmd里输入的端口号
    except IndexError:
        port = int(input("输入端口号:"))
    print(f"静态web服务器启动成功！现在，您可以在客户端输入：http://127.0.0.1:{port}来访问我们的服务器")
    http_server = HttpWebServer(port)
    http_server.accept_listen()


if __name__ == '__main__':
    start_server()
