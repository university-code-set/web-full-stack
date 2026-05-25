"""
闭包就是在一个函数里定义了一个内函数，并且内函数使用了外部函数的变量
"""


def out(num1):
    def inner(num2):
        nonlocal num1  # 在内函数声明使用的是外部函数的变量，类似global
        print(f"外部函数的变量为：{num1}")
        num1 += 1
        print(f"修改后的外部函数变量为:{num1}")
        return num1 + num2
    return inner  # 不加括号，代表返回函数本身


a = out(1)
result = a(2)
print(result)

"""
代码解读：
out(1) 代表调用out这个函数并传入一个参数1
a = out(1) 代表调用函数并接收函数的返回值，这里的返回值是一个函数名，也就是内函数整个函数
a(1) 代表调用内函数并传入一个参数2
result = a(1) 代表接收调用函数后的返回值
16 、17行代码还可以合并写成 result = out(1)(2) 此时result的结果与之前的结果一致 
"""
