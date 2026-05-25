"""
用生成器储存斐波那契数列的前n项
"""


def fibonacci(num):
    """
    :param num: 数列的前n项
    :return:
    """
    a = 0
    b = 1
    concurrent_index = 0
    while concurrent_index < num:
        result = a
        c = a
        a = b
        b = c + b
        # 上述代码还可以写成：a, b = b, a + b
        concurrent_index += 1
        yield result


value = fibonacci(10)
for i in value:
    print(i)


