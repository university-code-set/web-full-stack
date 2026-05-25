"""
用while循环模拟for循环底层实现原理
"""

# 定义可迭代对象
iterable = [1, 2, 3]

obj = iterable.__iter__()  # Python首先会调用可迭代对象的__iter__方法

while True:
    try:
        print(obj.__next__())  # 在每一次循环中for循环都会调用可迭代对象的__next__方法
    # 如果可迭代对象没有更多元素了，那么抛出StopIteration异常
    except StopIteration:  # 直到for循环捕获到了StopIteration异常，for循环结束
        print("可迭代对象的元素空了")
        break
