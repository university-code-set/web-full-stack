"""
元类：指定类由谁创建
对于任何类的创建，都是调用该类的元类的__call__方法
而在__call__中又是先调用该类__new__方法再调用__init__方法
如果一个类中声明了metaclass，那么这个类的子类也是由metaclass对应的类创建的
"""


# 该类是由type创建
# MyType是type的一个对象，也是type的子类
class MyType(type):
    def __new__(cls, *args, **kwargs):
        """创建类"""
        new_cls = super().__new__(cls, *args, **kwargs)
        # print(new_cls, 1)
        return new_cls  # 类

    def __init__(cls, *args, **kwargs):
        """
        self是MyType的实例，在这里就相当于MyClass
        :param args:
        :param kwargs:
        """
        super().__init__(*args, **kwargs)

    def __call__(cls, *args, **kwargs):
        """
        调用MyType类的new方法创建对象
        :param args:
        :param kwargs:
        :return: 对象的对象，这里指的是MyClass的对象
        """
        empty_object = cls.__new__(cls, *args, **kwargs)
        # print(empty_object, 2)
        cls.__init__(empty_object, *args, **kwargs)
        return empty_object  # 对象


# 该类是由MyType创建
# MyClass实际上是MyType的一个对象
# 所以当执行MyClass()时，会调用MyType的call方法
class MyClass(metaclass=MyType):
    def __init__(self, name):
        self.name = name


# 该类也是由MyType创建
class SubMyClass(MyClass):
    pass


if __name__ == '__main__':
    obj = MyClass('张三')  # 执行元类的__call__方法
    print(type(SubMyClass))
    # print(obj)
    # print(obj.name)
    # print(type(MyClass))
