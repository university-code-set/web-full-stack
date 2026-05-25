"""
装饰器名(参数1, 参数2...)
要实现上述功能，只需要在闭包的外部再用一个函数封装这个闭包即可
"""
import time


def calculator(name):  # 接收传入的参数
    def outer(func):
        def inner(*args, **kwargs):
            start = time.time()
            func(*args, **kwargs)
            print(f'\n{name}运行时间为：{time.time() - start}')
        return inner
    return outer


@calculator('函数a')  # 此处传入的参数将会给到闭包的最外层函数（calculator）
def function_a():
    for i in range(1000):
        print(i, end='')


@calculator('函数b')  # 此处传入的参数将会给到闭包的最外层函数（calculator）
def function_b():
    for i in range(100):
        print(i, end='')


function_a()
function_b()
