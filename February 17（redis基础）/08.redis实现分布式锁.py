"""
惰性删除：
        如果在使用 keys 或其他方式查询 Redis 数据库中的键时，你仍然看到了 lock_key 这个键，即使它已经设置了过期时间，那可能是因为 Redis 的内
    部机制导致的。在 Redis 中，过期键不会立即被删除，而是在访问键时进行惰性删除（lazy eviction）。这意味着即使键已经过期，它也可能会在内部
    存储中保留一段时间，直到某个操作试图访问它时才会被删除。
"""
from redis import Redis


connect = Redis()

lock_key = 'mykey'  # 锁名
lock_value = 0  # 锁对应的值

res = connect.getset(lock_key, lock_value)  # 设置成功之后返回None


if res is None:  # None表示没有其他进程竞争
    print('锁获取成功')
    connect.expire(lock_key, 30)  # 设置锁的过期时间，期间该进程可以对锁的值进行操作
    try:
        value = int(connect.get(lock_key))
        print(value)
        value += 1
        connect.set(lock_key, value)
        print(connect.get(lock_key))
    except Exception as e:
        print('操作异常', e)
    finally:
        import time
        time.sleep(20)
        connect.delete(lock_key)  # 无论操作成功与否，都要释放锁
else:
    print('锁获取失败')
