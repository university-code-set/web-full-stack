"""
装饰器的本质是一个闭包，但是类也可以变成一个装饰器
"""
import time


class Calculator:
    def __init__(self, func):  # 相当于闭包的外层函数
        self.func = func

    def __call__(self, *args, **kwargs):  # 添加call方法，就可以把一个类变成一个装饰器，相当于闭包的内层函数
        start = time.time()
        result = self.func(*args, **kwargs)
        print(time.time() - start)
        return result


@Calculator
def function(name, age):
    time.sleep(2)
    print(name, age)


a = function('张三', 19)
print(a)
