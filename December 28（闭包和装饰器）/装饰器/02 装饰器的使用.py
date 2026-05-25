"""
定义一个装饰器，用于计算函数执行的时间
"""
import time


def calculator(func):
    """计算执行时间函数"""
    def inner(*args, **kwargs):
        begin = time.time()
        func(*args, **kwargs)
        end = time.time()
        print("函数的执行时间为:", (end - begin))
    return inner


@calculator
def target():
    """目标函数"""
    for i in range(1000):
        print(i)


target()
