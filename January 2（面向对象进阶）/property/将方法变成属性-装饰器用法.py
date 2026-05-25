"""
将类中的方法设置成类属性
装饰器:
@property 将方法设置成类属性，只能读而不能修改，
@类方法名.setter 在将类方法设置成property后提供一个修改方式，
并且被修饰的方法名要与被property修饰的方法名相同

两个下划线表示私有：能被类本身使用，对象不可使用，子类更不能使用
"""


class Person(object):
    def __init__(self, _age=None):
        self.__age = _age

    @property
    def age(self):  # 提供访问方式
        return self.__age

    @age.setter  # 提供修改方式
    def age(self, value):
        if isinstance(value, int):  # 限制用户只能输入一个整数
            self.__age = value
        else:
            raise ValueError("请输入一个整数类型")  # 主动抛出异常


if __name__ == '__main__':
    person = Person(16)
    print(f"修改前的结果{person.age}")
    person.age = 18
    print(f'修改后的结果{person.age}')
