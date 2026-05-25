# 传统的方式创建类
class Test(object):
    var = 666

    def func(self):
        return 'hello'


# 用type创建一个类
# 类名 继承关系 成员
Test2 = type('Test2', (object,), {'var': 666, 'func': lambda self: 'hello'})

t1 = Test()
t2 = Test2()

print(t1.var)
print(t1.func())
print(t2.var)
print(t2.func())
