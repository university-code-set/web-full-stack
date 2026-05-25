"""
匿名函数即没有名字的函数
表达式：lambda 参数1, 参数2... : 处理后的参数
"""

result = lambda x: x + 1  # 定义了一个没有名字的函数，参数是x，返回值是x+1
print(result(1))

# 上述代码还可以写成
# def a(x):
#     return x + 1
# result = a(1)
# print(result)
