"""
只要在类中定义了__len__方法，就可以直接用len(对象名)
"""


class DataSet:
    def __init__(self):
        self.datas = list(range(10))

    def __len__(self):
        return len(self.datas)

    def __getitem__(self, item):
        return self.datas[item]


datas = DataSet()

print(len(datas))  # 等价于 datas.__len__()
print(datas[1])  # 调用一次__getitem__
print(datas[1:4])  # 多次调用__getitem__，返回一个列表
