"""
__new__实际上就是为一个类分配内存，如果程序员没有编写这个方法，那么系统将自动调用并分配内存
__new__比__init__先调用
"""


class Book:
    def __new__(cls, *args, **kwargs):
        print('执行__new__')
        p = super().__new__(cls)  # 指向内存的指针
        print(p)
        p.price = 99  # 为对象添加属性
        return p

    def __init__(self):
        print('执行__init__')


book = Book()
print(book.price)
