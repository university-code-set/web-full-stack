"""
发布者
"""
from redis import Redis


connect = Redis()

connect.publish('CCTV-1', '你好')
