"""
用递归函数实现输出斐波那契数列的前n项
"""

a = 0
b = 1


def fibonacci(n):
    global a, b
    print(a)
    if n == 1:
        return
    n -= 1
    a, b = b, a + b
    fibonacci(n)


fibonacci(10)
