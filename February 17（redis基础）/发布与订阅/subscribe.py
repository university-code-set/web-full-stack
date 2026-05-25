"""
订阅者
"""
from redis import Redis


connect = Redis()

publish = connect.pubsub()
publish.subscribe('CCTV-1')  # 订阅频道
publish.parse_response()
print('开始订阅')

while True:
    message = publish.parse_response()
    print(f'{message[1].decode()}频道有新的消息：{message[2].decode()}')
