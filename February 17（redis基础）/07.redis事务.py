"""
redis事务
"""
from redis import Redis, ConnectionPool
from redis.exceptions import WatchError


connection_pool = ConnectionPool(db=6)  # 创建连接池，一次请求多组操作
connect = Redis(connection_pool=connection_pool)


def demo_transaction():
    """演示"""
    pipe = connect.pipeline()  # 绑定事务
    try:
        pipe.multi()  # 事务的开始
        pipe.set('1000', 'value')  # 将该命令加入管道中，未被写入数据库
        print(1/0)
        pipe.execute()  # 提交，写入数据库
    except Exception as e:
        print(e)
        pipe.reset()  # 回滚


def listen():
    """
    监听一个或多个键
    若其中一个键发生，
    那么在执行execute的时候报错并抛出WatchError异常
    """
    pipe = connect.pipeline()
    pipe.watch('222')  # 监听222这个键，如果被其他人修改，那么事务回滚，要在事务开启前调用
    from time import sleep
    pipe.multi()
    print('开始执行业务')
    sleep(20)
    try:
        pipe.set('666', '00')
        pipe.execute()
        print('业务成功')
    except WatchError:
        print('业务失败')
        pipe.reset()  # 回滚


listen()
