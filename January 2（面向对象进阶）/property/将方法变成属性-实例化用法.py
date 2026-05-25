"""
    property本身上是一个类，因此也可以直接实例化对象
得到的实例化对象，就是一个方法属性
    倘若使用该方法将方法变成属性，那么需要额外定义一个公共访问方式（getXXX）和修改方式（setXXX）
并在实例化property的时候将这两个方法传入
"""


class Book:
    def __init__(self, name, price):
        self.name = name
        self.__price = price  # 私有属性是price

    def get_price(self):
        """私有属性的公共访问方式"""
        return self.__price

    def set_price(self, price):
        """私有属性的公共修改方式"""
        self.__price = price

    price = property(fget=get_price, fset=set_price)  # 通过property类提供私有变量的公共修改与访问方式


if __name__ == '__main__':
    book = Book('C++', 99)
    print(book.price)  # 自动调用get_price方法
    book.price = 111  # 自动调用set_price方法
    print(book.price)  # 自动调用get_price方法
