"""
在一个函数里，调用本身的函数叫做递归函数
递归函数能实现的，循环也能实现
"""


# 用递归实现循环，输出n次“你好”
def demo(index):
    print("你好")
    if index == 1:  # 递归结束的条件
        return
    # 递归不结束要执行的代码
    index -= 1
    demo(index)


demo(5)
