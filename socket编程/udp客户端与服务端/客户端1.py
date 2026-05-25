import socket

server_address = ('localhost', 8000)

udp_client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    send_content = input('请输入想要发送到服务器的数据：')
    if send_content == 'exit':
        print("客户端关闭了连接")
        break
    udp_client.sendto(send_content.encode(), server_address)
    print("数据发送成功！")
    recv_data, ip_port = udp_client.recvfrom(1024)  # 接收服务器发送的数据

    print(f"服务器发送过来的数据：{recv_data.decode()}")

udp_client.close()

