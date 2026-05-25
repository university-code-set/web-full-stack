"""
装饰器
在闭包的基础上，外部函数的参数用来接收一个函数，并且在内部函数调用这个传入的函数
装饰器本身是一个闭包
"""


def check(func):
    def login():
        func()
        print("请先登录")
    return login


@check  # 相当于check(comment)
def comment():
    print("发表评论")


@check  # 相当于check(shopping)
def shopping():
    print("购物")


comment()
shopping()
