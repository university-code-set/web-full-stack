import socket

# 创建客户端套接字对象
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 与服务器进行连接
client.connect(("localhost", 9091))
# 向服务器发送数据
send_data = "你好服务器, 我是客户端1".encode("utf-8")
client.send(send_data)
# 接收服务器的响应
recv_data = client.recv(1024).decode('utf-8')
print(f"服务器返回的响应为:{recv_data}")
# 关闭客户端
client.close()
